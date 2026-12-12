"""The card number is typed on PayRight's own card form, never on a page of the product."""

# kd-holds: A939
# kd-fake: PayRight at its wire

import unittest
import urllib.parse

from tests import drive, support
from tests.fake_payright import DECLINED, STARTS, FakePayRight

ADA, BEA, CY, DEE, EVE = (f"subscriber{number:06d}" for number in range(1, 6))
PRICES = {ADA: "180.00", BEA: "95.50", CY: "60.00", DEE: "45.00", EVE: "30.00"}
SHEET = support.TICKETS + "".join(
    f"Subscriber {code[-1]},s{code[-1]}@example.org,A{code[-1]},2031-06-30,{price},{code}\n"
    for code, price in PRICES.items()
)
PAY = support.words("button", support.plan_page("renew.html"))


class TheCardForm(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.payright = FakePayRight(cls.addClassCleanup)
        cls.product = support.Product(cls.addClassCleanup).loaded(SHEET).paying(cls.payright)

    def opens(self, code):
        return self.product.opens(self.product.ticket(code))

    def asked(self, code):
        """Every payment asked for at this subscriber's price: no two of them pay the same."""
        pence = int(PRICES[code].replace(".", ""))
        return [each for each in self.payright.payments() if each["amount"] == pence]

    def at_the_card_form(self, code):
        """One who has pressed the button that pays: (the person, what the card form was given)."""
        person = self.opens(code)
        person.press(PAY.replace("180.00", PRICES[code]))
        return person, dict(urllib.parse.parse_qsl(urllib.parse.urlsplit(person.address()).query))

    def came_back(self, person):
        """The address PayRight's card form sent this person back to, its card_token in it."""
        return next(each for each in person.addresses() if "card_token=" in each)

    def test_the_button_leads_to_payrights_card_form_with_where_to_come_back_to(self):
        person, given = self.at_the_card_form(ADA)
        self.assertEqual(person.address().split("?")[0], self.payright.address + "/card-form")
        self.assertTrue(given["return_to"].startswith(self.product.address + "/"), given)
        self.assertEqual(self.asked(ADA), [])

    def test_no_page_of_the_product_takes_a_card_number_or_loads_a_script(self):
        person = self.opens(ADA)
        self.assertNotIn("<script", person.source())
        with self.assertRaises(drive.Refused):
            person.fill("Card number", STARTS)

    def test_the_payment_is_asked_for_with_the_token_the_card_form_made(self):
        person = self.opens(BEA)
        support.pays(person, "£95.50", STARTS)
        (asked,) = self.asked(BEA)
        self.assertTrue(self.came_back(person).endswith("card_token=" + asked["card_token"]))
        self.assertNotIn("<script", person.source())

    def test_a_return_with_no_card_token_sends_nothing_and_shows_what_their_link_shows(self):
        _person, given = self.at_the_card_form(CY)
        self.assertEqual(self.product.opens(given["return_to"]).source(), self.opens(CY).source())
        self.assertEqual(self.asked(CY), [])

    def test_a_return_with_a_token_already_sent_sends_nothing_and_shows_what_their_link_shows(self):
        person = self.opens(DEE)
        support.pays(person, "£45.00", DECLINED)
        self.assertEqual(
            self.product.opens(self.came_back(person)).source(), self.opens(DEE).source()
        )
        self.assertEqual(len(self.asked(DEE)), 1)

    def test_a_return_while_a_payment_is_being_taken_sends_nothing_and_shows_their_link(self):
        person = self.opens(EVE)
        support.pays(person, "£30.00", STARTS)
        back = self.came_back(person).split("?")[0]
        another = self.product.opens(f"{self.payright.address}/card-form?return_to={back}")
        another.fill("Card number", STARTS)
        another.press("Use this card")
        self.assertEqual(another.source(), self.opens(EVE).source())
        self.assertEqual(len(self.asked(EVE)), 1)


class WhatIsLogged(unittest.TestCase):
    def test_the_card_token_is_kept_out_of_it(self):
        payright = FakePayRight(self.addCleanup)
        product = support.Product(self.addCleanup).loaded(SHEET).paying(payright)
        support.pays(product.opens(product.ticket(ADA)), "£180.00", STARTS)
        (asked,) = payright.payments()
        self.assertNotIn(asked["card_token"], product.stop())
