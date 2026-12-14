"""A load stopped midway through writing what is kept leaves what was kept before it."""

# kd-branch: A938: a load stopped while it writes loads nothing, and what was loaded before stands

import unittest

from tests import support

ADA = "adareyes00000001"
SHEET = support.TICKETS + f"Ada Reyes,ada@example.org,A1,2031-06-30,180.00,{ADA}\n"
MANY = 5000
CODES = [f"subscriber{number:06d}" for number in range(MANY)]
LONG = support.TICKETS + "".join(
    f"Subscriber {number},s{number}@example.org,Z{number},2031-06-30,60.00,{code}\n"
    for number, code in enumerate(CODES)
)
MOST = 64 * 1024  # what was kept before is smaller than this, and what LONG makes is larger


class LoadStopped(unittest.TestCase):
    def test_the_product_starts_on_what_was_kept_before_and_the_load_kept_nothing(self):
        product = support.Product(self.addCleanup).loaded(SHEET).start()
        before = product.opens(product.ticket(ADA)).source()
        product.stop()
        status, error, *_paths = product.load(LONG, support.OFFICE, most=MOST)
        self.assertNotEqual(status, 0, error)
        product.start()
        self.assertEqual(product.opens(product.ticket(ADA)).source(), before)
        self.assertEqual(product.opens(product.ticket(CODES[0])).status(), 404)
