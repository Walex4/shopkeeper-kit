---
name: margin-check
description: >
  This skill should be used when the user asks "what's my margin", "am I making money on this",
  "can I afford X% off", "what should I price this at", "check profit per order", or before any
  price change, discount, sale or new product decision. It calculates profit per order with all
  platform and payment fees using the bundled margin.py script.
metadata:
  version: "0.1.0"
---

# Margin check

Work out the real profit per order: price minus discount, product cost, shipping paid to the supplier, payment fees, platform fees, other per-order costs and ad spend. Never estimate in prose. Always run the script.

## Before you start
1. Load the `house-rules` skill: rules plus platform notes. (Folder version: `house-rules.md` and `platforms/` at the kit root.)
2. Read `store/store-profile.md`. If it does not exist, run `store-setup` first.

## Map fees by platform
Use the fees in the store profile's "Money" section. If they're blank, look them up on the official pricing page and write them back with today's date.

| Platform | `--pay-pct` / `--pay-fixed` | `--platform-pct` / `--platform-fixed` |
|---|---|---|
| Shopify | Shopify Payments rate for the plan | the third-party gateway fee %, only if not using Shopify Payments |
| Etsy | Etsy Payments processing rate for the shop's country | transaction fee % / listing fee charged per sale |
| WooCommerce | the gateway rate (WooPayments, Stripe, PayPal) | usually 0 |

Add `--other` for packaging, inserts or per-order app fees. Add `--ads` for ad spend per order (0 for organic). Use `--floor` and `--floor-pct` for the owner's margin floor.

## Steps

1. **Collect the numbers for every variant.** Variants of one product often cost different amounts. A discount decision must hold for the worst one.
   - list price
   - unit cost: Shopify keeps it per variant (`inventoryItem.unitCost` in the Admin API, or "Cost per item" in the admin), and supplier apps usually write it there. Otherwise take it from `~~supplier app` or the owner's cost sheet. If it's missing, say so. Never guess.
   - shipping cost to the main market. It's often a flat amount per supplier route; take it from the store profile's "Money" section.
   - shipping charged to the customer

2. **Run the script.** It's `scripts/margin.py` in this skill:
   ```bash
   python3 scripts/margin.py --price 34.99 --cost 9.50 --shipping 3.20 \
     --pay-pct 2.9 --pay-fixed 0.30 --discount 15 --floor 0
   ```
   For many products, write a CSV (`product,price,cost,shipping,discount`) and run `--csv file.csv` with the fee options as defaults. Add `--json` when another skill needs the numbers.

3. **Read the result:**
   - `profit` and `margin_pct` at the given discount
   - `meets_floor`
   - `break_even_price`, the lowest price with zero profit at no discount
   - `max_discount_pct`, the deepest discount that still meets the floor

4. **Recommend.** Judge each product by its worst variant, the one with the lowest `max_discount_pct`.
   - Below the floor: suggest a price that meets it, a cheaper variant, or a backup supplier (`backup-supplier`).
   - Above the floor: give the safe discount ceiling.
   - Price changes are Ask first. Present them; don't apply them.

5. **Record** one row per product in `store/products-watch.csv`, using its worst variant: profit at full price, profit at the planned sale %, and the max safe discount.

## Output
A table: product | price | customer pays | fees | profit | margin % | meets floor | break-even price | max safe discount. Then one recommendation line per product that needs action.

## Notes
- Shopify's monthly plan, a WooCommerce host and app subscriptions are overhead, not per-order costs. Leave them out here; `weekly-numbers` covers them.
- For a "break even is fine" goal, set `--floor 0`. For "never lose money", also set `--floor 0.01`.
- If a discount applies to the whole order, but the free-shipping cost is fixed per order, run with `--shipping-charged 0` and the real shipping cost.
