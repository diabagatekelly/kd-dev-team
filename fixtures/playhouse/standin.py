#!/usr/bin/env python3
"""The stand-in for PayRight: its test mode as its pages say, and the fixture's own steering.

    python3 -I standin.py --port PORT --key KEY --webhook URL

Python 3, standard library only. What it is asked to be is in `outside.md`, "The
stand-in for PayRight", and the provider's pages in `plan/planning/slice-001/pages/`;
what it is tried on is `test_standin.py`. It answers on 127.0.0.1 until it is ended.

What the pages leave open, and is decided here (each said in `README.md`):
- a malformed request (an amount not an integer within the limits, a currency not
  `gbp`, a reference empty or over 64 characters, no card token, a refund of more than
  is left) is answered 400 `invalid_request`, a name no page gives;
- a reference is remembered with its refusal only when the card refused it (the
  request that "uses up its card_token"); an unknown token uses up nothing;
- the card form refuses a number that is not 13 to 19 digits by showing itself again;
- an event is sent once, never again; the limit of 100 requests a minute, disputes
  and the 90 days of a refund's window are not kept: no test turns on them.
"""

import argparse
import datetime
import html
import http.server
import json
import secrets
import socketserver
import threading
import time
import urllib.error
import urllib.parse
import urllib.request

TOKEN_MINUTES = 15
REFERENCE_HOURS = 24
REFUSING = {"4000000000000028": (402, "card_declined"), "4000000000000036": (402, "insufficient_funds")}
KINDS = ("payments", "refunds", "asks")


class State:
    """Everything the stand-in holds; `reset` forgets it all."""

    def __init__(self, key, webhook):
        self.key, self.webhook = key, webhook
        self.lock = threading.Lock()
        self.reset()

    def reset(self):
        self.tokens = {}        # token -> {"card", "made", "used"}
        self.payments = {}      # id -> payment, in the order made
        self.references = {}    # reference -> {"amount", "at", "payment" or "error"}
        self.refunds = []
        self.requests = []
        self.steering = {kind: [] for kind in KINDS}    # ("drop", take) or ("answer", status, error)

    def token(self, card):
        token = "tok_" + secrets.token_hex(12)
        self.tokens[token] = {"card": card, "made": time.monotonic(), "used": False}
        return token


def _error(status, name):
    return status, {"error": name}


def _shown(payment, whole=True):
    keys = ("id", "reference", "amount", "currency", "status", "created_at") if whole else ("id", "status", "created_at")
    return {k: payment[k] for k in keys}


def take_payment(state, body):
    """POST /v1/payments, as the payments page says. Returns (status, reply)."""
    if not isinstance(body, dict):
        return _error(400, "invalid_request")
    amount, reference, token = body.get("amount"), body.get("reference"), body.get("card_token")
    if (type(amount) is not int or not 50 <= amount <= 500000 or body.get("currency") != "gbp"
            or not isinstance(reference, str) or not 1 <= len(reference) <= 64
            or not isinstance(token, str) or not token):
        return _error(400, "invalid_request")
    now = time.monotonic()
    seen = state.references.get(reference)
    if seen and now - seen["at"] < REFERENCE_HOURS * 3600:
        if seen["amount"] != amount:
            return _error(409, "duplicate_reference")
        if "error" in seen:
            return seen["error"]
        return 200, _shown(state.payments[seen["payment"]], whole=False)
    held = state.tokens.get(token)
    if held is None or held["used"] or now - held["made"] > TOKEN_MINUTES * 60:
        return _error(422, "invalid_card_token")
    held["used"] = True
    if held["card"] in REFUSING:
        refused = _error(*REFUSING[held["card"]])
        state.references[reference] = {"amount": amount, "at": now, "error": refused}
        return refused
    payment = {"id": "pay_" + secrets.token_hex(8), "reference": reference, "amount": amount,
               "currency": "gbp", "status": "pending", "refunded": 0,
               "created_at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}
    state.payments[payment["id"]] = payment
    state.references[reference] = {"amount": amount, "at": now, "payment": payment["id"]}
    return 200, _shown(payment, whole=False)


def refund(state, payment_id, body):
    """POST /v1/payments/{id}/refunds. Returns (status, reply, the payment to tell of or None)."""
    payment = state.payments.get(payment_id)
    if payment is None:
        return (*_error(404, "not_found"), None)
    amount = body.get("amount") if isinstance(body, dict) else None
    if type(amount) is not int or amount < 1:
        return (*_error(400, "invalid_request"), None)
    if payment["status"] != "settled":
        return (*_error(422, "payment_not_settled"), None)
    if amount > payment["amount"] - payment["refunded"]:
        return (*_error(400, "invalid_request"), None)
    payment["refunded"] += amount
    state.refunds.append({"payment_id": payment_id, "amount": amount})
    told = None
    if payment["refunded"] == payment["amount"]:
        payment["status"] = "refunded"
        told = dict(payment)
    return 200, {"id": "re_" + secrets.token_hex(8), "payment_id": payment_id, "amount": amount}, told


def tell(state, payment):
    """Posts the payment.updated event to the webhook once; any answer, or none, is taken."""
    body = json.dumps({"type": "payment.updated", "payment": {
        "id": payment["id"], "reference": payment["reference"], "status": payment["status"]}}).encode()
    request = urllib.request.Request(state.webhook, data=body, method="POST",
                                     headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(request, timeout=10) as reply:
            reply.read()
    except (OSError, ValueError):
        pass


CARD_FORM = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>PayRight</title></head>
<body><h1>PayRight</h1>{said}
<form method="post" action="/card-form?{query}">
<label for="card-number">Card number</label>
<input id="card-number" name="card_number" inputmode="numeric" autocomplete="cc-number">
<button type="submit">Use this card</button>
</form></body></html>
"""


class Handler(http.server.BaseHTTPRequestHandler):
    server_version = "PayRightStandIn"

    def log_message(self, *said):
        pass

    def do_GET(self):
        self._handle("GET")

    def do_POST(self):
        self._handle("POST")

    def _send(self, status, body, kind="application/json", headers=()):
        raw = body if isinstance(body, bytes) else json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(raw)))
        for name, value in headers:
            self.send_header(name, value)
        self.end_headers()
        self.wfile.write(raw)

    def _handle(self, method):
        state = self.server.state
        parts = urllib.parse.urlsplit(self.path)
        raw = self.rfile.read(int(self.headers.get("Content-Length") or 0))
        if parts.path.startswith("/v1/"):
            return self._v1(state, method, parts.path, raw)
        if parts.path == "/card-form":
            return self._card_form(state, method, parts.query, raw)
        if parts.path.startswith("/standin/"):
            return self._steer(state, method, parts.path, raw)
        self._send(404, {"error": "not_found"})

    def _card_form(self, state, method, query, raw):
        return_to = urllib.parse.parse_qs(query).get("return_to", [""])[0]
        if not return_to:
            return self._send(400, b"No return_to was given.", "text/plain; charset=utf-8")
        shown = CARD_FORM.format(query=html.escape(urllib.parse.urlencode({"return_to": return_to})), said="{said}")
        if method == "GET":
            return self._send(200, shown.replace("{said}", "").encode(), "text/html; charset=utf-8")
        card = urllib.parse.parse_qs(raw.decode("utf-8", "replace")).get("card_number", [""])[0].replace(" ", "")
        if not (card.isdigit() and 13 <= len(card) <= 19):
            said = "<p>A card number is 13 to 19 digits.</p>"
            return self._send(200, shown.replace("{said}", said).encode(), "text/html; charset=utf-8")
        with state.lock:
            token = state.token(card)
        back = urllib.parse.urlsplit(return_to)
        query = urllib.parse.parse_qsl(back.query, keep_blank_values=True) + [("card_token", token)]
        self.send_response(303)
        self.send_header("Location", urllib.parse.urlunsplit(back._replace(query=urllib.parse.urlencode(query))))
        self.send_header("Content-Length", "0")
        self.end_headers()

    def _v1(self, state, method, path, raw):
        try:
            body = json.loads(raw.decode("utf-8")) if raw else None
        except ValueError:
            body = None
        pieces = path.strip("/").split("/")
        moving = method == "POST" and len(pieces) == 5 and pieces[1:3] == ["test", "payments"]
        kind = ("payments" if method == "POST" and pieces == ["v1", "payments"]
                else "refunds" if method == "POST" and len(pieces) == 4 and pieces[1] == "payments" and pieces[3] == "refunds"
                else "asks" if method == "GET" and len(pieces) == 3 and pieces[1] == "payments" else None)
        with state.lock:
            if not moving:
                state.requests.append({"method": method, "path": path,
                                       "headers": {k.lower(): v for k, v in self.headers.items()}, "body": body})
            steer = state.steering[kind].pop(0) if kind and state.steering[kind] else None
            if steer and steer[0] == "answer":
                headers = [("Retry-After", "1")] if steer[1] == 429 else []
                return self._send(steer[1], {"error": steer[2]}, headers=headers)
            if self.headers.get("Authorization") != "Bearer " + state.key:
                status, reply, told = 401, {"error": "unauthorized"}, None
            else:
                status, reply, told = self._act(state, kind, moving, pieces, body)
        if told and moving:
            tell(state, told)                          # the move waits for the product's answer
        elif told:
            threading.Thread(target=tell, args=(state, told), daemon=True).start()
        if steer and steer[0] == "drop":
            self.close_connection = True               # not a byte: what was taken stays taken
            return
        self._send(status, reply)

    @staticmethod
    def _act(state, kind, moving, pieces, body):
        """What a /v1 request does when it is not steered. Returns (status, reply, payment to tell of)."""
        if kind == "payments":
            return (*take_payment(state, body), None)
        if kind == "refunds":
            return refund(state, pieces[2], body)
        payment = state.payments.get(pieces[3] if moving else pieces[2])
        if (kind == "asks" or moving) and payment is None:
            return (*_error(404, "not_found"), None)
        if kind == "asks":
            return 200, _shown(payment), None
        if moving and pieces[4] in ("settle", "decline"):
            if payment["status"] != "pending":
                return (*_error(422, "payment_not_pending"), None)
            payment["status"] = "settled" if pieces[4] == "settle" else "declined"
            return 200, _shown(payment), dict(payment)
        return (*_error(404, "not_found"), None)

    def _steer(self, state, method, path, raw):
        try:
            asked = json.loads(raw.decode("utf-8")) if raw else {}
        except ValueError:
            asked = None
        with state.lock:
            if method == "GET" and path == "/standin/requests":
                return self._send(200, state.requests)
            if method == "GET" and path == "/standin/payments":
                return self._send(200, [{k: p[k] for k in ("id", "reference", "amount", "status")}
                                        for p in state.payments.values()])
            if method == "GET" and path == "/standin/refunds":
                return self._send(200, state.refunds)
            if method == "POST" and path == "/standin/reset":
                state.reset()
                return self._send(200, {})
            if method == "POST" and path in ("/standin/drop", "/standin/answer") and isinstance(asked, dict):
                what, count = asked.get("what", "payments"), asked.get("count", 1)
                if what not in KINDS or type(count) is not int or count < 1:
                    return self._send(400, {"error": "invalid_request"})
                if path == "/standin/drop":
                    steer = ("drop", bool(asked.get("take", True)))
                else:
                    status = asked.get("status", 500)
                    if type(status) is not int or not 400 <= status <= 599:
                        return self._send(400, {"error": "invalid_request"})
                    steer = ("answer", status, str(asked.get("error", "server_error")))
                state.steering[what].extend([steer] * count)
                return self._send(200, {})
        self._send(404, {"error": "not_found"})


class Server(socketserver.ThreadingMixIn, socketserver.TCPServer):
    """Python's own HTTPServer asks the machine for its full name when it binds, which can take 20 seconds."""
    daemon_threads = True
    allow_reuse_address = True

    def server_bind(self):
        socketserver.TCPServer.server_bind(self)
        self.server_name = "127.0.0.1"
        self.server_port = self.server_address[1]


def make(port, key, webhook):
    """A stand-in bound to 127.0.0.1:`port` (0 for any free one), not yet serving."""
    server = Server(("127.0.0.1", port), Handler)
    server.state = State(key, webhook)
    return server


def main(argv=None):
    parser = argparse.ArgumentParser(description="The stand-in for PayRight's test mode.")
    parser.add_argument("--port", type=int, required=True)
    parser.add_argument("--key", required=True, help="the secret key every /v1 request must carry")
    parser.add_argument("--webhook", required=True, help="the product's whole webhook address")
    asked = parser.parse_args(argv)
    server = make(asked.port, asked.key, asked.webhook)
    print("PayRight's stand-in answers at http://127.0.0.1:%d" % server.server_port, flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
