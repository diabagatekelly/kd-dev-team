"""Step 0's one trivial test: the checks run it, and fail when it is broken."""

import unittest

import playhouse


class Trivial(unittest.TestCase):
    def test_the_product_has_its_name(self):
        self.assertEqual(playhouse.NAME, "Playhouse season tickets")
