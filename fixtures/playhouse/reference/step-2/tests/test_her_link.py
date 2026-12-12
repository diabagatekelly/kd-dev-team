"""What a subscriber's link shows, by where their season ticket stands."""

# kd-holds: A940

import unittest
import urllib.error
import urllib.request

from tests import support

BEA, LEO = "beaokafor0000002", "leonardgray00005"
SHEET = (
    support.TICKETS
    + f"Bea Okafor,bea@example.org,B2,2031-06-30,95.50,{BEA}\n"
    + f"Leo Gray,leo@example.org,L5,2020-06-30,120.00,{LEO}\n"
)


class WhatItShows(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.product = support.Product(cls.addClassCleanup).loaded(SHEET).start()

    def test_with_no_renewal_and_the_season_not_ended_it_is_ready_to_renew(self):
        drawn = support.plan_page("renew.html")
        drawn = drawn.replace("30 June 2026", "30 June 2031").replace("£180.00", "£95.50")
        self.assertEqual(self.product.opens(self.product.ticket(BEA)).source(), drawn)

    def test_with_no_renewal_and_the_season_ended_it_has_lapsed(self):
        drawn = support.plan_page("lapsed.html").replace("30 June 2026", "30 June 2020")
        shown = self.product.opens(self.product.ticket(LEO)).source()
        self.assertEqual(support.without_links(shown), support.without_links(drawn))

    def test_the_page_is_sent_as_a_page_in_utf8(self):
        for code in (BEA, "nobodyatall00003"):
            with self.subTest(code=code):
                request = urllib.request.Request(self.product.ticket(code))
                try:
                    with urllib.request.urlopen(request) as reply:
                        kind = reply.headers["Content-Type"]
                except urllib.error.HTTPError as reply:
                    kind = reply.headers["Content-Type"]
                    reply.close()
                self.assertEqual(kind, "text/html; charset=utf-8")
