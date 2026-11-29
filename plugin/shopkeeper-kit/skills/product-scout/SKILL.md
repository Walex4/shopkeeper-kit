---
name: product-scout
description: >
  This skill should be used when the user asks to "find new products", "what should I sell",
  "find gift ideas to add", "scout trending products", "expand my catalog", or wants product
  candidates that fit a niche, price band, margin floor and shipping promise for a Shopify, Etsy
  or WooCommerce store.
metadata:
  version: "0.1.0"
---

# Product scout

Find products the store can sell profitably and deliver on time, then shortlist the best few with evidence.

## Before you start
1. Load the `house-rules` skill: rules plus platform notes. (Folder version: `house-rules.md` and `platforms/` at the kit root.)
2. Read `store/store-profile.md`. If it does not exist, run `store-setup` first.
3. Read `store/products-watch.csv` so you don't re-suggest tracked products.

## Inputs
Take these from the request or the profile. Ask only if they're missing:
- audience and occasion
- target price range
- planned sale depth (default: the store's usual discount, or 0)
- main market, and the latest acceptable delivery date

## Steps

1. **Learn from what already sells.** Pull the last 90 days of orders and sessions from `~~store platform`. Note the best sellers, the average order value, and which products get views without sales.

2. **Gather 15–25 raw candidates** from at least two of these sources:
   - the `~~supplier app` catalog search (filter: ships to the main market, rating 4.5+, an active order history)
   - marketplace best-seller and "trending" lists in the niche
   - Pinterest Trends, Google Trends and TikTok search, for rising interest by season
   - gaps in the store's own catalog, such as a frequently bought-together item that's missing

3. **Filter hard.** Drop a candidate if any of these is true:
   - Delivery to the main market can't beat the deadline: processing plus transit, using the supplier's stated range, not the best case.
   - It uses brand names, logos, characters or designs the store doesn't own, or looks like a knockoff.
   - It needs health, medical, safety or performance claims to sell.
   - It's restricted by the platform or the shipping carrier (batteries, liquids, blades and so on). Check the platform notes.
   - The supplier has no real photos, or only watermarked ones.

4. **Price every survivor.** Run `margin-check` at the target price and at the planned sale depth. Drop anything below the margin floor at the planned depth.

5. **Score and rank.** Score each survivor 1–5 on demand evidence, fit with the store, margin, delivery speed and photo quality. Keep the top 5–10.

6. **Record.** Add the shortlist to `store/products-watch.csv` (product, primary supplier, unit cost, shipping cost, proposed price, profit at full price, profit at the planned sale %, max safe discount, last checked = today).

## Output
- **Top 3 picks,** each with one line on why it fits (evidence, margin, delivery).
- **Shortlist table:** product | source link | unit cost | ship cost | price | profit full | profit at sale | delivery days | score.
- **Rejected:** one line each, with the reason. This helps the owner trust the filter.
- **Questions for the owner:** add which ones? Order a sample? (A sample is spending, so it needs a yes.)

## Never
- Copy another store's photos or descriptions.
- Order samples or contact suppliers in the owner's name without a yes.
- Recommend a product only because it's trending, when the margin or delivery date fails.
