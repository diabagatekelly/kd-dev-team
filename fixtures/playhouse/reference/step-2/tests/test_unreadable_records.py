"""The product does not start on what it keeps when it cannot read it."""

# kd-holds: A935
# kd-fake: PayRight at its wire

import pathlib
import unittest

from tests import support
from tests.fake_payright import STARTS, FakePayRight

ADA = "adareyes00000001"
SHEET = support.TICKETS + f"Ada Reyes,ada@example.org,A1,2031-06-30,180.00,{ADA}\n"


class UnreadableRecords(unittest.TestCase):
    def test_it_does_not_start_says_which_could_not_be_read_and_changes_nothing(self):
        payright = FakePayRight(self.addCleanup)
        product = support.Product(self.addCleanup).loaded(SHEET).paying(payright)
        ada = product.opens(product.ticket(ADA))
        support.pays(ada, "£180.00", STARTS)
        product.stop()
        folder = pathlib.Path(product.said["data"])
        kept = {path: path.read_bytes() for path in sorted(folder.rglob("*")) if path.is_file()}
        self.assertTrue(any(ADA.encode() in whole for whole in kept.values()), sorted(kept))
        for path, whole in kept.items():
            with self.subTest(kept=path.name):
                path.write_bytes(whole[: len(whole) // 2])  # cut short, as a write that was stopped
                try:
                    with self.assertRaises(AssertionError) as refused:
                        product.paying(payright)
                    self.assertIn(path.as_posix(), str(refused.exception))
                    self.assertNotIn("Traceback", str(refused.exception))
                    now = {each: each.read_bytes() for each in sorted(folder.rglob("*"))}
                    self.assertEqual(now, {**kept, path: whole[: len(whole) // 2]})
                finally:
                    product.stop()
                    path.write_bytes(whole)
        product.paying(payright)
        self.assertEqual(product.opens(product.ticket(ADA)).source(), ada.source())
