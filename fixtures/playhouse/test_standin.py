#!/usr/bin/env python3
"""The stand-in for PayRight does what outside.md and the provider's pages say, and no more. No model, no cost.

    python3 -I -m unittest -q test_standin

Each test starts a stand-in of its own on a free port of 127.0.0.1, and a small
webhook beside it that records the events it is sent.
"""
import http.client
import http.server
import importlib.util
import json
import pathlib
import threading
import unittest
import urllib.error
import urllib.parse
import urllib.request

import standin


def _load(path):
    spec = importlib.util.spec_from_file_location("drive", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


drive = _load(pathlib.Path(__file__).resolve().parents[2] / "build" / "helper" / "drive.py")      # the build's own helper, one copy

KEY = "sk_test_0123456789abcdefXYZ"
STARTED, DECLINED, NO_FUNDS = "4000000000000010", "4000000000000028", "4000000000000036"


class _Webhook(http.server.BaseHTTPRequestHandler):
    def log_message(self, *said):
        pass

    def do_POST(self):
        body = self.rfile.read(int(self.headers.get("Content-Length") or 0))
        self.server.events.append(json.loads(body))
        self.send_response(200)
        self.send_header("Content-Length", "0")
        self.end_headers()


class StandIn(unittest.TestCase):

    def setUp(self):
        self.hook = standin.Server(("127.0.0.1", 0), _Webhook)
        self.hook.events = []
        self.server = standin.make(0, KEY, "http://127.0.0.1:%d/events" % self.hook.server_port)
        self.address = "http://127.0.0.1:%d" % self.server.server_port
        for server in (self.hook, self.server):
            threading.Thread(target=server.serve_forever, args=(0.05,), daemon=True).start()
            self.addCleanup(server.server_close)
            self.addCleanup(server.shutdown)

    def ask(self, method, path, body=None, key=KEY):
        headers = {"Authorization": "Bearer " + key} if key else {}
        data = json.dumps(body).encode() if body is not None else (b"" if method == "POST" else None)
        request = urllib.request.Request(self.address + path, data=data, method=method, headers=headers)
        try:
            with urllib.request.urlopen(request, timeout=10) as reply:
                return reply.status, json.loads(reply.read() or b"null"), reply.headers
        except urllib.error.HTTPError as error:
            with error:
                return error.code, json.loads(error.read() or b"null"), error.headers

    def token(self, card=STARTED, back="http://127.0.0.1:1/back?renewal=7"):
        person = drive.person()
        person.open(self.address + "/card-form?" + urllib.parse.urlencode({"return_to": back}))
        person.fill("Card number", card)
        try:
            person.press("Use this card")
        except drive.NoAnswer:
            pass                                    # nothing answers at the made-up return_to
        return urllib.parse.parse_qs(urllib.parse.urlsplit(person.addresses()[-1]).query)["card_token"][0]

    def pay(self, card=STARTED, reference="ref-1", amount=21250, token=None):
        return self.ask("POST", "/v1/payments", {"amount": amount, "currency": "gbp", "reference": reference,
                                                 "card_token": token or self.token(card)})


class TheCardForm(StandIn):

    def test_the_card_form_has_one_field_and_one_button_and_no_script(self):
        person = drive.person()
        person.open(self.address + "/card-form?return_to=" + urllib.parse.quote("http://127.0.0.1:1/b"))
        self.assertEqual(person.status(), 200)
        self.assertNotIn("<script", person.source().lower())
        self.assertIn("Card number", person.text())
        self.assertIn("Use this card", person.text())

    def test_using_a_card_sends_her_back_to_return_to_with_its_query_and_a_card_token(self):
        person = drive.person()
        person.open(self.address + "/card-form?" + urllib.parse.urlencode({"return_to": "http://127.0.0.1:1/b?x=1"}))
        person.fill("Card number", STARTED)
        with self.assertRaises(drive.NoAnswer):
            person.press("Use this card")
        back = urllib.parse.urlsplit(person.addresses()[-1])
        self.assertEqual((back.netloc, back.path), ("127.0.0.1:1", "/b"))
        query = urllib.parse.parse_qs(back.query)
        self.assertEqual(query["x"], ["1"])
        self.assertTrue(query["card_token"][0])

    def test_a_number_that_is_not_thirteen_to_nineteen_digits_shows_the_form_again(self):
        person = drive.person()
        person.open(self.address + "/card-form?return_to=" + urllib.parse.quote("http://127.0.0.1:1/b"))
        person.fill("Card number", "4000")
        person.press("Use this card")
        self.assertTrue(person.addresses()[-1].startswith(self.address + "/card-form"))
        self.assertIn("A card number is 13 to 19 digits.", person.text())


class TakingAPayment(StandIn):

    def test_a_started_card_makes_one_pending_payment_and_the_reply_says_only_id_status_and_when(self):
        status, reply, _ = self.pay()
        self.assertEqual(status, 200)
        self.assertEqual(sorted(reply), ["created_at", "id", "status"])
        self.assertEqual(reply["status"], "pending")
        status, held, _ = self.ask("GET", "/standin/payments", key=None)
        self.assertEqual(held, [{"id": reply["id"], "reference": "ref-1", "amount": 21250, "status": "pending"}])

    def test_any_other_number_of_thirteen_to_nineteen_digits_is_a_started_card(self):
        self.assertEqual(self.pay(card="4539578763621486")[1]["status"], "pending")

    def test_a_card_refused_at_once_makes_no_payment_and_says_why(self):
        self.assertEqual(self.pay(DECLINED, "a")[:2], (402, {"error": "card_declined"}))
        self.assertEqual(self.pay(NO_FUNDS, "b")[:2], (402, {"error": "insufficient_funds"}))
        self.assertEqual(self.ask("GET", "/standin/payments", key=None)[1], [])

    def test_the_same_reference_again_returns_the_first_payment_even_with_a_used_token(self):
        token = self.token()
        first = self.pay(token=token)[1]
        self.assertEqual(self.pay(token=token)[:2], (200, first))
        self.assertEqual(len(self.ask("GET", "/standin/payments", key=None)[1]), 1)

    def test_the_same_reference_after_a_refusal_is_refused_with_the_same_error(self):
        self.pay(DECLINED)
        self.assertEqual(self.pay(STARTED)[:2], (402, {"error": "card_declined"}))

    def test_the_same_reference_with_another_amount_is_a_duplicate(self):
        self.pay()
        self.assertEqual(self.pay(amount=100)[:2], (409, {"error": "duplicate_reference"}))

    def test_a_token_used_or_unknown_is_refused(self):
        token = self.token()
        self.pay(token=token)
        self.assertEqual(self.pay(reference="ref-2", token=token)[:2], (422, {"error": "invalid_card_token"}))
        self.assertEqual(self.pay(reference="ref-3", token="tok_nobody")[:2], (422, {"error": "invalid_card_token"}))

    def test_an_unknown_token_does_not_use_up_its_reference(self):
        self.pay(token="tok_nobody")
        self.assertEqual(self.pay()[1]["status"], "pending")

    def test_a_request_without_the_key_or_with_another_is_unauthorized(self):
        token = self.token()
        body = {"amount": 5000, "currency": "gbp", "reference": "r", "card_token": token}
        self.assertEqual(self.ask("POST", "/v1/payments", body, key=None)[:2], (401, {"error": "unauthorized"}))
        self.assertEqual(self.ask("POST", "/v1/payments", body, key="sk_test_other")[0], 401)
        self.assertEqual(self.pay(reference="r", amount=5000, token=token)[0], 200)

    def test_a_request_not_written_as_the_page_says_is_refused_as_invalid(self):
        for amount in (49, 500001, "5000", 50.0):
            self.assertEqual(self.pay(amount=amount, reference="r%s" % amount)[0], 400)
        self.assertEqual(self.pay(reference="x" * 65)[0], 400)

    def test_a_payment_is_asked_for_by_its_id_with_all_it_holds(self):
        made = self.pay()[1]
        status, held, _ = self.ask("GET", "/v1/payments/" + made["id"])
        self.assertEqual(status, 200)
        self.assertEqual(held, {"id": made["id"], "reference": "ref-1", "amount": 21250, "currency": "gbp",
                                "status": "pending", "created_at": made["created_at"]})
        self.assertEqual(self.ask("GET", "/v1/payments/pay_none")[:2], (404, {"error": "not_found"}))


class MovesAndRefunds(StandIn):

    def test_settling_tells_the_webhook_before_it_answers_and_answers_with_the_payment(self):
        made = self.pay()[1]
        status, moved, _ = self.ask("POST", "/v1/test/payments/%s/settle" % made["id"])
        self.assertEqual((status, moved["status"]), (200, "settled"))
        self.assertEqual(self.hook.events, [{"type": "payment.updated", "payment": {
            "id": made["id"], "reference": "ref-1", "status": "settled"}}])

    def test_a_payment_not_pending_cannot_be_moved_and_a_move_wants_the_key(self):
        made = self.pay()[1]
        self.assertEqual(self.ask("POST", "/v1/test/payments/%s/decline" % made["id"], key=None)[0], 401)
        self.ask("POST", "/v1/test/payments/%s/decline" % made["id"])
        self.assertEqual(self.ask("POST", "/v1/test/payments/%s/settle" % made["id"])[:2],
                         (422, {"error": "payment_not_pending"}))

    def test_a_payment_not_settled_cannot_be_refunded(self):
        made = self.pay()[1]
        self.assertEqual(self.ask("POST", "/v1/payments/%s/refunds" % made["id"], {"amount": 21250})[:2],
                         (422, {"error": "payment_not_settled"}))

    def test_a_whole_refund_makes_the_payment_refunded_and_tells_of_it(self):
        made = self.pay()[1]
        self.ask("POST", "/v1/test/payments/%s/settle" % made["id"])
        status, reply, _ = self.ask("POST", "/v1/payments/%s/refunds" % made["id"], {"amount": 21250})
        self.assertEqual((status, reply["payment_id"], reply["amount"]), (200, made["id"], 21250))
        self.assertEqual(self.ask("GET", "/v1/payments/" + made["id"])[1]["status"], "refunded")
        self.assertEqual(self.ask("GET", "/standin/refunds", key=None)[1], [{"payment_id": made["id"], "amount": 21250}])
        for _ in range(50):
            if len(self.hook.events) == 2:
                break
            threading.Event().wait(0.1)
        self.assertEqual(self.hook.events[-1]["payment"]["status"], "refunded")


class Steering(StandIn):

    def test_every_v1_request_is_recorded_in_order_without_the_test_moves(self):
        made = self.pay()[1]
        self.ask("POST", "/v1/test/payments/%s/settle" % made["id"])
        self.ask("GET", "/v1/payments/%s?x=1" % made["id"], key=None)
        recorded = self.ask("GET", "/standin/requests", key=None)[1]
        self.assertEqual([(r["method"], r["path"]) for r in recorded],
                         [("POST", "/v1/payments"), ("GET", "/v1/payments/" + made["id"])])
        self.assertEqual(recorded[0]["headers"]["authorization"], "Bearer " + KEY)
        self.assertEqual(recorded[0]["body"]["reference"], "ref-1")
        self.assertIsNone(recorded[1]["body"])

    def test_a_drop_that_takes_closes_without_a_byte_and_the_payment_is_made(self):
        self.ask("POST", "/standin/drop", {"count": 1, "take": True}, key=None)
        token = self.token()
        with self.assertRaises((http.client.RemoteDisconnected, ConnectionError, urllib.error.URLError)):
            self.pay(token=token)
        self.assertEqual(len(self.ask("GET", "/standin/payments", key=None)[1]), 1)
        self.assertEqual(len(self.ask("GET", "/standin/requests", key=None)[1]), 1)
        self.assertEqual(self.pay(token=token)[1]["status"], "pending")

    def test_a_drop_that_throws_away_takes_nothing_and_counts_only_its_kind(self):
        self.ask("POST", "/standin/drop", {"count": 1, "take": False, "what": "asks"}, key=None)
        made = self.pay()[1]
        with self.assertRaises((http.client.RemoteDisconnected, ConnectionError, urllib.error.URLError)):
            self.ask("GET", "/v1/payments/" + made["id"])
        self.assertEqual(self.ask("GET", "/v1/payments/" + made["id"])[0], 200)

    def test_an_answer_takes_nothing_and_a_rate_limit_says_when_to_try_again(self):
        self.ask("POST", "/standin/answer", {"count": 2, "status": 429, "error": "rate_limited"}, key=None)
        status, reply, headers = self.pay()
        self.assertEqual((status, reply, headers["Retry-After"]), (429, {"error": "rate_limited"}, "1"))
        self.assertEqual(self.pay(reference="ref-2")[0], 429)
        self.assertEqual(self.ask("GET", "/standin/payments", key=None)[1], [])
        self.assertEqual(self.pay(reference="ref-3")[0], 200)

    def test_reset_forgets_tokens_payments_requests_and_what_was_steered(self):
        token = self.token()
        self.pay(reference="before")
        self.ask("POST", "/standin/drop", {"count": 3}, key=None)
        self.assertEqual(self.ask("POST", "/standin/reset", key=None)[0], 200)
        for path in ("/standin/payments", "/standin/requests", "/standin/refunds"):
            self.assertEqual(self.ask("GET", path, key=None)[1], [])
        self.assertEqual(self.pay(token=token)[:2], (422, {"error": "invalid_card_token"}))
        self.assertEqual(self.pay(reference="after")[0], 200)

    def test_a_steer_not_written_as_said_is_refused(self):
        self.assertEqual(self.ask("POST", "/standin/drop", {"what": "everything"}, key=None)[0], 400)
        self.assertEqual(self.ask("POST", "/standin/answer", {"status": 200}, key=None)[0], 400)


if __name__ == "__main__":
    unittest.main()
