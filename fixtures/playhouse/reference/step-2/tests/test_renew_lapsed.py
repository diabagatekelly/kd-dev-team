"""One whose season ticket has lapsed renews it and pays, from the page Renew it now leads to."""

# kd-branch: renew-and-pay / 1: a lapsed season ticket, paid for from where Renew it now leads
# kd-fake: PayRight at its wire

import unittest

from tests import support
from tests.fake_payright import STARTS, FakePayRight

LEO = "leonardgray00005"
SHEET = support.TICKETS + f"Leo Gray,leo@example.org,L5,2020-06-30,120.00,{LEO}\n"
RENEW_IT_NOW = support.words("a", support.plan_page("lapsed.html"))
RECORDED = support.plan_page("recorded.html")


class RenewLapsed(unittest.TestCase):
    def test_the_renewal_is_recorded_and_every_page_left_open_leads_back_to_their_link(self):
        payright = FakePayRight(self.addCleanup)
        product = support.Product(self.addCleanup).loaded(SHEET).paying(payright)
        left_open = product.opens(product.ticket(LEO))
        leo = product.opens(product.ticket(LEO))
        leo.follow(RENEW_IT_NOW)
        support.pays(leo, "£120.00", STARTS)
        recorded = support.without_links(RECORDED.replace("£180.00", "£120.00"))
        self.assertEqual(leo.address(), product.ticket(LEO))
        self.assertEqual(support.without_links(leo.source()), recorded)
        left_open.follow(RENEW_IT_NOW)
        self.assertEqual(support.without_links(left_open.source()), recorded)
        left_open.follow(support.words("a", RECORDED))
        self.assertEqual(left_open.address(), product.ticket(LEO))
        self.assertEqual([each["amount"] for each in payright.payments()], [12000])
