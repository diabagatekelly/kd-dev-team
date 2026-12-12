"""A subscriber renews their season ticket and pays by card."""

# kd-holds: renew-and-pay / 1
# kd-fake: PayRight at its wire

import unittest

from tests import support
from tests.fake_payright import STARTS, FakePayRight

ADA = "adareyes00000001"
SHEET = support.TICKETS + f"Ada Reyes,ada@example.org,A1,2031-06-30,180.00,{ADA}\n"
RECORDED = support.plan_page("recorded.html")


class RenewAndPay(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.payright = FakePayRight(cls.addClassCleanup)
        cls.product = support.Product(cls.addClassCleanup).loaded(SHEET).paying(cls.payright)
        cls.walked = None

    @property
    def ada(self):
        """Ada, who has renewed and paid: walked once, by the first test that asks."""
        if type(self).walked is None:
            person = self.product.opens(self.product.ticket(ADA))
            support.pays(person, "£180.00", STARTS)
            type(self).walked = person
        return type(self).walked

    def test_they_are_shown_that_the_renewal_is_recorded_and_the_payment_is_being_taken(self):
        self.assertEqual(self.ada.status(), 200)
        self.assertEqual(support.without_links(self.ada.source()), support.without_links(RECORDED))

    def test_they_are_shown_it_at_their_link_and_whenever_they_open_it_again(self):
        self.assertEqual(self.ada.address(), self.product.ticket(ADA))
        again = self.product.opens(self.product.ticket(ADA))
        self.assertEqual(again.source(), self.ada.source())
        again.follow(support.words("a", RECORDED))
        self.assertEqual((again.address(), again.source()), (self.ada.address(), self.ada.source()))

    def test_one_payment_was_asked_for_as_payrights_pages_say(self):
        self.assertEqual(self.ada.status(), 200)
        (sent,) = self.payright.sent
        self.assertEqual(sent["path"], "/v1/payments")
        self.assertEqual(sent["headers"]["authorization"], f"Bearer {self.payright.key}")
        asked = sent["body"]
        self.assertEqual((asked["amount"], asked["currency"]), (18000, "gbp"))
        self.assertTrue(0 < len(asked["reference"]) <= 64)
        self.assertEqual(sorted(asked), ["amount", "card_token", "currency", "reference"])
