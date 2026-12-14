"""A payment asked for whose reply is lost: the renewal was recorded first, and stays recorded."""

# kd-branch: A939: her renewal is recorded as waiting for its payment before it is asked for
# kd-fake: PayRight at its wire

import contextlib
import unittest

from tests import drive, support
from tests.fake_payright import STARTS, FakePayRight

ADA = "adareyes00000001"
SHEET = support.TICKETS + f"Ada Reyes,ada@example.org,A1,2031-06-30,180.00,{ADA}\n"
UNKNOWN = support.plan_page("unknown.html")


class ReplyLost(unittest.TestCase):
    def test_her_payment_is_not_yet_known_through_a_restart_and_none_is_asked_for_again(self):
        payright = FakePayRight(self.addCleanup)
        product = support.Product(self.addCleanup).loaded(SHEET).paying(payright)
        ada = product.opens(product.ticket(ADA))
        payright.replying = False
        with contextlib.suppress(drive.NoAnswer):  # what she is shown at once is A941's
            support.pays(ada, "£180.00", STARTS)
        product.stop()
        payright.replying = True
        product.paying(payright)
        # Still at PayRight's card form, she uses a card again, and is sent back to the product.
        ada.fill("Card number", STARTS)
        ada.press("Use this card")
        self.assertEqual((ada.address(), ada.source()), (product.ticket(ADA), UNKNOWN))
        self.assertEqual(product.opens(product.ticket(ADA)).source(), UNKNOWN)
        self.assertEqual(len(payright.payments()), 1)
