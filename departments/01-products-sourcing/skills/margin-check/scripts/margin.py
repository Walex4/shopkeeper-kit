#!/usr/bin/env python3
"""Per-order margin calculator for small online stores.

Works for Shopify, Etsy and WooCommerce: every fee is an input, nothing is
hard-coded. Run with --help for options.

Single product:
  python3 margin.py --price 34.99 --cost 9.50 --shipping 3.20 \
      --pay-pct 2.9 --pay-fixed 0.30 --discount 15 --floor 0

Many products (CSV with a header row; column names match the long option
names without dashes, e.g. price,cost,shipping,discount):
  python3 margin.py --csv products.csv --pay-pct 2.9 --pay-fixed 0.30

Outputs profit per order, margin, break-even price and the deepest discount
that still meets the floor.
"""
import argparse
import csv
import json
import sys

FIELDS = ["price", "cost", "shipping", "shipping_charged", "discount",
          "pay_pct", "pay_fixed", "platform_pct", "platform_fixed",
          "other", "ads", "floor", "floor_pct"]


def calc(price, cost, shipping=0.0, shipping_charged=0.0, discount=0.0,
         pay_pct=0.0, pay_fixed=0.0, platform_pct=0.0, platform_fixed=0.0,
         other=0.0, ads=0.0, floor=0.0, floor_pct=0.0):
    """Return a dict describing one order of one unit.

    price            list price of the item
    cost             what the store pays the supplier for the item
    shipping         what the store pays to ship it (0 if included in cost)
    shipping_charged what the customer pays for shipping
    discount         percent off the item price (0-100)
    pay_pct/fixed    payment processing fee on the amount charged
    platform_pct     marketplace fee as % of the amount charged (e.g. Etsy transaction fee)
    platform_fixed   marketplace fixed fee per order (e.g. Etsy listing renewal on sale)
    other            other per-order costs (packaging, inserts, per-order app fees)
    ads              ad spend per order (0 for organic)
    floor            minimum profit per order the owner accepts
    floor_pct        minimum profit as % of the amount charged
    """
    d = discount / 100.0
    item_charged = price * (1 - d)
    charged = item_charged + shipping_charged
    pct = (pay_pct + platform_pct) / 100.0
    fees = charged * pct + pay_fixed + platform_fixed
    fixed_costs = cost + shipping + other + ads + pay_fixed + platform_fixed
    profit = charged - fees - cost - shipping - other - ads
    margin = (profit / charged * 100.0) if charged else 0.0

    k = 1 - pct  # share of each charged dollar the store keeps after % fees
    f = floor_pct / 100.0
    # Smallest charged amount that meets both floors
    need_abs = (floor + fixed_costs) / k if k > 0 else float("inf")
    need_pct = fixed_costs / (k - f) if (k - f) > 0 else float("inf")
    need_charged = max(need_abs, need_pct)
    need_item = need_charged - shipping_charged
    max_discount = (1 - need_item / price) * 100.0 if price else 0.0
    max_discount = max(0.0, min(100.0, max_discount))
    break_even_price = fixed_costs / k - shipping_charged if k > 0 else float("inf")

    return {
        "price": round(price, 2),
        "discount_pct": round(discount, 2),
        "customer_pays": round(charged, 2),
        "fees": round(fees, 2),
        "product_and_shipping_cost": round(cost + shipping, 2),
        "other_costs": round(other + ads, 2),
        "profit": round(profit, 2),
        "margin_pct": round(margin, 1),
        "meets_floor": profit >= floor - 1e-9 and margin >= floor_pct - 1e-9,
        "break_even_price": round(break_even_price, 2),
        "max_discount_pct": round(max_discount, 1),
    }


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--csv", help="CSV of products; options act as defaults for missing columns")
    p.add_argument("--json", action="store_true", help="print JSON instead of a table")
    for name in FIELDS:
        p.add_argument("--" + name.replace("_", "-"), type=float, default=None)
    a = p.parse_args(argv)
    defaults = {k: getattr(a, k) for k in FIELDS if getattr(a, k) is not None}

    rows = []
    if a.csv:
        with open(a.csv, newline="", encoding="utf-8") as fh:
            for r in csv.DictReader(fh):
                vals = dict(defaults)
                for k in FIELDS:
                    if r.get(k) not in (None, ""):
                        vals[k] = float(r[k])
                if "price" not in vals or "cost" not in vals:
                    print(f"skipping row without price/cost: {r}", file=sys.stderr)
                    continue
                out = calc(**vals)
                out["product"] = r.get("product") or r.get("name") or ""
                rows.append(out)
    else:
        if "price" not in defaults or "cost" not in defaults:
            p.error("--price and --cost are required (or use --csv)")
        rows.append(calc(**defaults))

    if a.json:
        print(json.dumps(rows if a.csv else rows[0], indent=2))
        return 0
    cols = ["product", "price", "discount_pct", "customer_pays", "fees", "profit",
            "margin_pct", "meets_floor", "break_even_price", "max_discount_pct"]
    if not a.csv:
        cols = cols[1:]
    print(" | ".join(cols))
    for r in rows:
        print(" | ".join(str(r.get(c, "")) for c in cols))
    return 0


if __name__ == "__main__":
    sys.exit(main())
