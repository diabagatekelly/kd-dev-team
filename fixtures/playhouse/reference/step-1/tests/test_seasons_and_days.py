"""A season is its last day, today is the machine's date; how a day and an amount are written."""

# kd-holds: A944

import re
import unittest

from tests import support

RUNNING, ENDED, EARLY = "runsto2031june01", "endedin2020june2", "earlyinmarch0003"
SHEET = (
    support.TICKETS
    + f"Ada Reyes,ada@example.org,A1,2031-06-30,180.00,{RUNNING}\n"
    + f"Bea Okafor,bea@example.org,B2,2020-06-30,95.50,{ENDED}\n"
    + f"Cy Vance,cy@example.org,C3,2031-03-06,7.05,{EARLY}\n"
)
READY, LAPSED = support.plan_page("renew.html"), support.plan_page("lapsed.html")


def heading(page):
    return re.search(r"<h1>(.*?)</h1>", page).group(1)


class SeasonsAndDays(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.product = support.Product(cls.addClassCleanup).loaded(SHEET).start()

    def opens(self, code):
        return self.product.opens(self.product.ticket(code))

    def test_a_season_ticket_whose_last_day_is_to_come_is_for_this_season(self):
        self.assertIn(heading(READY), self.opens(RUNNING).text())

    def test_one_whose_last_day_has_passed_has_lapsed(self):
        self.assertIn(heading(LAPSED), self.opens(ENDED).text())

    def test_a_lapsed_one_can_still_be_renewed_and_is_not_told_how_long_this_season_runs(self):
        person = self.opens(ENDED)
        person.follow(re.search(r"<a [^>]*>(.*?)</a>", LAPSED).group(1))
        drawn = "".join(line for line in READY.splitlines(True) if "30 June 2026" not in line)
        self.assertEqual(person.source(), drawn.replace("£180.00", "£95.50"))

    def test_a_day_below_10_is_written_with_one_figure(self):
        sentence = re.search(r"<p>(.*30 June 2026.*)</p>", READY).group(1)
        self.assertIn(sentence.replace("30 June 2026", "6 March 2031"), self.opens(EARLY).text())

    def test_an_amount_is_the_sheets_price(self):
        button = re.search(r"<button>(.*?)</button>", READY).group(1)
        self.assertIn(button.replace("£180.00", "£7.05"), self.opens(EARLY).text())
