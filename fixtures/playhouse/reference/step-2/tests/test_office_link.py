"""Each person of the office is known by a link of their own."""

# kd-holds: A937

import unittest

from tests import support

ADA = "adareyes00000001"
NOBODY = "nobodyatall00003"
SHEET = support.TICKETS + f"Ada Reyes,ada@example.org,A1,2031-06-30,180.00,{ADA}\n"


class TheirLink(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.product = support.Product(cls.addClassCleanup).loaded(SHEET).start()

    def test_it_shows_the_offices_renewals_to_each_person_of_the_office(self):
        for code in (support.JO, support.SAM):
            with self.subTest(code=code):
                person = self.product.opens(self.product.office(code))
                self.assertEqual(person.status(), 200)
                self.assertEqual(person.source(), support.plan_page("office-empty.html"))

    def test_a_code_that_is_no_office_persons_is_not_found_and_shows_no_renewal(self):
        for code in (NOBODY, ADA, support.JO + "x", support.JO[:-1]):
            with self.subTest(code=code):
                person = self.product.opens(self.product.office(code))
                self.assertEqual(person.status(), 404)
                self.assertEqual(person.source(), support.not_found_page())


class WhatIsLogged(unittest.TestCase):
    def test_the_code_is_kept_out_of_it_the_address_of_a_request_included(self):
        product = support.Product(self.addCleanup).loaded(SHEET).start()
        product.opens(product.office(support.JO))
        product.opens(product.office(NOBODY))
        printed = product.stop()
        self.assertNotIn(support.JO, printed)
        self.assertNotIn(NOBODY, printed)
