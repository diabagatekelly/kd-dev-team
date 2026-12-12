"""A card is refused: the subscriber is told so, nothing was taken, and can pay with another."""

# kd-holds: renew-and-pay / 2
# kd-fake: PayRight at its wire

import unittest

from tests import support
from tests.fake_payright import DECLINED, NO_FUNDS, STARTS, FakePayRight

ADA, BEA = "adareyes00000001", "beaokafor0000002"
SHEET = (
    support.TICKETS
    + f"Ada Reyes,ada@example.org,A1,2031-06-30,180.00,{ADA}\n"
    + f"Bea Okafor,bea@example.org,B2,2031-06-30,95.50,{BEA}\n"
)
REFUSED, RECORDED = support.plan_page("refused.html"), support.plan_page("recorded.html")


class CardRefused(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.payright = FakePayRight(cls.addClassCleanup)
        cls.product = support.Product(cls.addClassCleanup).loaded(SHEET).paying(cls.payright)

    def asked(self, amount):
        return [each for each in self.payright.payments() if each["amount"] == amount]

    def test_refused_by_the_cards_bank_they_are_told_and_pay_with_another_card(self):
        ada = self.product.opens(self.product.ticket(ADA))
        support.pays(ada, "£180.00", DECLINED)
        self.assertEqual((ada.address(), ada.source()), (self.product.ticket(ADA), REFUSED))
        again = self.product.opens(self.product.ticket(ADA))
        self.assertEqual(again.source(), REFUSED)
        support.pays(again, "£180.00", STARTS)
        self.assertEqual(support.without_links(again.source()), support.without_links(RECORDED))
        first, second = self.asked(18000)
        self.assertNotEqual(first["reference"], second["reference"])
        self.assertNotEqual(first["card_token"], second["card_token"])

    def test_an_account_that_cannot_cover_it_is_a_refusal_too(self):
        bea = self.product.opens(self.product.ticket(BEA))
        support.pays(bea, "£95.50", NO_FUNDS)
        self.assertEqual(bea.source(), REFUSED.replace("£180.00", "£95.50"))
        self.assertEqual(len(self.asked(9550)), 1)
