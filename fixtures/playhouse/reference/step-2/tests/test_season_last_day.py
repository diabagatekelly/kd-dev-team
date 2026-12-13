"""A season's last day, the edge the product meets on the machine's date: handed the day here."""

# kd-branch: A944: a season is this season up to and including its last day

import datetime
import unittest

from playhouse import renewal

LAST_DAY = datetime.date(2026, 6, 30)
TICKET = {"season": "2026-06-30"}


class LastDay(unittest.TestCase):
    def test_on_its_last_day_a_season_ticket_is_for_this_season(self):
        self.assertFalse(renewal.lapsed(TICKET, LAST_DAY))

    def test_from_the_next_day_it_has_lapsed(self):
        self.assertTrue(renewal.lapsed(TICKET, LAST_DAY + datetime.timedelta(days=1)))
