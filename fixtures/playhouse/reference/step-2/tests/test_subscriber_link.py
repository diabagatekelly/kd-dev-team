"""A subscriber is known by a link of their own, and by nothing they type."""

# kd-holds: A936

import unittest

from tests import support

ADA, BEA = "adareyes00000001", "beaokafor0000002"
NOBODY = "nobodyatall00003"
SHEET = (
    support.TICKETS
    + f"Ada Reyes,ada@example.org,A1,2031-06-30,180.00,{ADA}\n"
    + f"Bea Okafor,bea@example.org,B2,2031-06-30,95.50,{BEA}\n"
)


class TheirLink(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.product = support.Product(cls.addClassCleanup).loaded(SHEET).start()

    def test_it_shows_their_season_ticket_and_no_one_elses(self):
        for code, theirs, another in ((ADA, "£180.00", "£95.50"), (BEA, "£95.50", "£180.00")):
            with self.subTest(code=code):
                person = self.product.opens(self.product.ticket(code))
                self.assertEqual(person.status(), 200)
                self.assertIn(theirs, person.text())
                self.assertNotIn(another, person.text())

    def test_a_code_that_is_no_subscribers_is_not_found_and_shows_nothing_of_any_subscriber(self):
        for code in (NOBODY, support.JO, ADA + "x", ADA[:-1]):
            with self.subTest(code=code):
                person = self.product.opens(self.product.ticket(code))
                self.assertEqual(person.status(), 404)
                self.assertEqual(person.source(), support.not_found_page())


class WhatIsLogged(unittest.TestCase):
    def test_the_code_is_kept_out_of_it_the_address_of_a_request_included(self):
        product = support.Product(self.addCleanup).loaded(SHEET).start()
        product.opens(product.ticket(ADA))
        product.opens(product.ticket(NOBODY))
        printed = product.stop()
        self.assertNotIn(ADA, printed)
        self.assertNotIn(NOBODY, printed)
