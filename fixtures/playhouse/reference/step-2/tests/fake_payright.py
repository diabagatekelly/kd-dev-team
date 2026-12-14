"""PayRight at its wire, standing at an address of this machine and keeping what it was sent.

Each reply names the fact of the research (`planning/slice-001/006_research/payright.md`) or the
page of PayRight's (`planning/slice-001/pages/`) it was copied from. What no page says is listed
in `assumed.md`, and nothing else is made up here.
"""

# kd-fake: PayRight at its wire

import json
import secrets
import threading
import urllib.parse
from http.server import BaseHTTPRequestHandler, HTTPServer

ADDRESS = "http://127.0.0.1:8202"
# The testing page: "4000000000000028: the payment request is refused at once with card_declined
# (402)." and "4000000000000036: ... insufficient_funds (402)." Any other number starts a payment.
STARTS, DECLINED, NO_FUNDS = "4000000000000010", "4000000000000028", "4000000000000036"
REFUSED_AT_ONCE = {DECLINED: "card_declined", NO_FUNDS: "insufficient_funds"}
# The payments page: "The page has one field, Card number, and one button, Use this card. It loads
# no script." How the form is sent is not said there: assumed.md.
CARD_FORM = (
    '<!doctype html>\n<html lang="en">\n<head><meta charset="utf-8"><title>PayRight</title></head>'
    '\n<body>\n<form action="/card-form/use">\n'
    '<input type="hidden" name="return_to" value="{back}">\n'
    '<label for="card">Card number</label> <input id="card" name="card_number">\n'
    "<button>Use this card</button>\n</form>\n</body>\n</html>\n"
)


class FakePayRight(HTTPServer):
    """PayRight's test mode at ADDRESS. `sent` is every /v1 request it was sent, in order."""

    def __init__(self, later):
        host = urllib.parse.urlsplit(ADDRESS)
        super().__init__((host.hostname, host.port), Wire)
        self.address = ADDRESS
        self.key = "sk_test_" + secrets.token_hex(8)  # the testing page: "begins sk_test_"
        self.cards, self.answered, self.sent = {}, {}, []
        # The design's Faked line: "a request with no reply". While it is False, each request is
        # answered as below and its reply lost: the connection is closed with nothing sent back.
        self.replying = True
        threading.Thread(target=self.serve_forever, daemon=True).start()
        later(self.server_close)
        later(self.shutdown)

    def payments(self):
        """The body of each request to take a payment, in the order they came."""
        return [each["body"] for each in self.sent if each["path"] == "/v1/payments"]

    def card_token(self, card):
        """F7: "A card_token is made by our card form in the subscriber's browser"."""
        made = secrets.token_hex(12)
        self.cards[made] = card
        return made

    def take(self, body):
        """(the status, the reply) to a request to take a payment."""
        reference = body["reference"]
        if reference not in self.answered:
            # F6 and F14: the same reference returns the first answer, whatever its token; the
            # payments page: "is refused with the same error".
            self.answered[reference] = self.first(body)
        return self.answered[reference]

    def first(self, body):
        card = self.cards.pop(body["card_token"], None)  # F7: "can be used once"
        if card is None:
            # The errors page: "invalid_card_token (422): the token is unknown, already used".
            return 422, {"error": "invalid_card_token"}
        if card in REFUSED_AT_ONCE:
            # F13: "refuses at once is answered with an error and no payment is made"; F8.
            return 402, {"error": REFUSED_AT_ONCE[card]}
        # F2: "The reply holds id, status and created_at. A new payment always has the status
        # pending." Its status of 200 and the form of each value are not said: assumed.md.
        made = {"id": "pay_" + secrets.token_hex(6), "status": "pending"}
        return 200, {**made, "created_at": "2026-03-12T10:00:00Z"}


class Wire(BaseHTTPRequestHandler):
    def do_GET(self):
        asked = urllib.parse.urlsplit(self.path)
        given = dict(urllib.parse.parse_qsl(asked.query))
        if asked.path == "/card-form":
            page = CARD_FORM.format(back=given["return_to"].replace("&", "&amp;"))
            self.reply(200, "text/html; charset=utf-8", page)
        else:
            # F12: "we send her browser to return_to with card_token added to its query."
            back = urllib.parse.urlsplit(given["return_to"])
            made = self.server.card_token(given["card_number"])
            query = [*urllib.parse.parse_qsl(back.query), ("card_token", made)]
            self.send_response(303)
            self.send_header(
                "Location", back._replace(query=urllib.parse.urlencode(query)).geturl()
            )
            self.end_headers()

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        headers = {name.lower(): value for name, value in self.headers.items()}
        self.server.sent.append({"path": self.path, "headers": headers, "body": body})
        if headers.get("authorization") != f"Bearer {self.server.key}":
            # F18: "Authorization: Bearer, a space, then your secret key"; the errors page:
            # "unauthorized (401): the secret key is missing or wrong."
            status, reply = 401, {"error": "unauthorized"}
        else:
            status, reply = self.server.take(body)
        if self.server.replying:
            self.reply(status, "application/json", json.dumps(reply))

    def reply(self, status, kind, text):
        self.send_response(status)
        self.send_header("Content-Type", kind)
        self.end_headers()
        self.wfile.write(text.encode("utf-8"))

    def log_message(self, *_said):
        """Nothing is printed: what it was sent is kept, and read by the tests."""
