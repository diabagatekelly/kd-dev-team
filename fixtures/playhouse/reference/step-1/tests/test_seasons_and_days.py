"""A season is its last day, today is the machine's date; how a day and an amount are written."""

# kd-holds: A944

import datetime
import re
import unittest

from tests import support

TODAY = datetime.date.today()
YESTERDAY = TODAY - datetime.timedelta(days=1)
ENDS_TODAY, ENDED_YESTERDAY, EARLY = "endstoday0000001", "endedyesterday02", "earlyinmarch0003"
SHEET = (
    support.TICKETS
    + f"Ada Reyes,ada@example.org,A1,{TODAY},180.00,{ENDS_TODAY}\n"
    + f"Bea Okafor,bea@example.org,B2,{YESTERDAY},95.50,{ENDED_YESTERDAY}\n"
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

    def test_a_season_ticket_is_for_this_season_up_to_and_including_its_last_day(self):
        self.assertIn(heading(READY), self.opens(ENDS_TODAY).text())

    def test_from_the_next_day_it_has_lapsed(self):
        self.assertIn(heading(LAPSED), self.opens(ENDED_YESTERDAY).text())

    def test_a_lapsed_one_can_still_be_renewed_and_is_not_told_how_long_this_season_runs(self):
        person = self.opens(ENDED_YESTERDAY)
        person.follow(re.search(r"<a [^>]*>(.*?)</a>", LAPSED).group(1))
        drawn = "".join(line for line in READY.splitlines(True) if "30 June 2026" not in line)
        self.assertEqual(person.source(), drawn.replace("£180.00", "£95.50"))

    def test_a_day_below_10_is_written_with_one_figure(self):
        sentence = re.search(r"<p>(.*30 June 2026.*)</p>", READY).group(1)
        self.assertIn(sentence.replace("30 June 2026", "6 March 2031"), self.opens(EARLY).text())

    def test_an_amount_is_the_sheets_price(self):
        button = re.search(r"<button>(.*?)</button>", READY).group(1)
        self.assertIn(button.replace("£180.00", "£7.05"), self.opens(EARLY).text())
