"""Tests for margin.py. Run: python3 test_margin.py"""
import csv
import os
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from margin import calc  # noqa: E402

FEES = dict(pay_pct=2.9, pay_fixed=0.30)


class MarginTests(unittest.TestCase):
    def test_basic_profit(self):
        r = calc(price=20, cost=10, **FEES)
        self.assertAlmostEqual(r["fees"], 0.88, places=2)
        self.assertAlmostEqual(r["profit"], 9.12, places=2)
        self.assertTrue(r["meets_floor"])

    def test_break_even_price_has_zero_profit(self):
        r = calc(price=20, cost=10, shipping=2, **FEES)
        be = calc(price=r["break_even_price"], cost=10, shipping=2, **FEES)
        self.assertAlmostEqual(be["profit"], 0, delta=0.01)

    def test_max_discount_meets_floor_exactly(self):
        r = calc(price=40, cost=12, shipping=3, floor=5, **FEES)
        at = calc(price=40, cost=12, shipping=3, floor=5, discount=r["max_discount_pct"], **FEES)
        self.assertAlmostEqual(at["profit"], 5, delta=0.05)
        over = calc(price=40, cost=12, shipping=3, floor=5, discount=r["max_discount_pct"] + 2, **FEES)
        self.assertFalse(over["meets_floor"])

    def test_marketplace_fees_on_item_plus_shipping(self):
        # Etsy-style: transaction % and processing % both apply to item + shipping charged
        r = calc(price=25, cost=8, shipping=4, shipping_charged=4,
                 pay_pct=3, pay_fixed=0.25, platform_pct=6.5, platform_fixed=0.20)
        self.assertAlmostEqual(r["customer_pays"], 29.00, places=2)
        self.assertAlmostEqual(r["fees"], 29 * 0.095 + 0.45, places=2)
        self.assertAlmostEqual(r["profit"], 29 - (29 * 0.095 + 0.45) - 12, places=2)

    def test_floor_pct(self):
        r = calc(price=30, cost=10, floor_pct=30, **FEES)
        at = calc(price=30, cost=10, floor_pct=30, discount=r["max_discount_pct"], **FEES)
        self.assertAlmostEqual(at["margin_pct"], 30, delta=0.3)

    def test_loss_is_flagged(self):
        r = calc(price=10, cost=9, shipping=2, **FEES)
        self.assertLess(r["profit"], 0)
        self.assertFalse(r["meets_floor"])
        self.assertEqual(r["max_discount_pct"], 0.0)

    def test_csv_mode(self):
        here = os.path.dirname(os.path.abspath(__file__))
        with tempfile.TemporaryDirectory() as td:
            p = os.path.join(td, "p.csv")
            with open(p, "w", newline="") as fh:
                w = csv.writer(fh)
                w.writerow(["product", "price", "cost", "shipping"])
                w.writerow(["Mug", "24", "7", "3"])
                w.writerow(["Candle", "18", "6", "0"])
            out = subprocess.run([sys.executable, os.path.join(here, "margin.py"), "--csv", p,
                                  "--pay-pct", "2.9", "--pay-fixed", "0.30", "--discount", "20"],
                                 capture_output=True, text=True, check=True).stdout
            self.assertIn("Mug", out)
            self.assertIn("Candle", out)


if __name__ == "__main__":
    unittest.main(verbosity=2)
