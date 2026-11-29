---
name: weekly-numbers
description: >
  This skill should be used when the user asks "how did we do this week", "weekly report", "show
  my numbers", "why aren't people buying", "where is my traffic coming from", "what's my
  conversion rate", or for the scheduled Monday report. It pulls sessions, conversion, orders,
  revenue and profit, compares them with last week and the goal, and recommends three changes.
metadata:
  version: "0.1.0"
---

# Weekly numbers

Turn the week's data into three decisions. Compute everything in code from exported data. Never estimate in prose.

## Before you start
1. Load the `house-rules` skill: rules plus platform notes. (Folder version: `house-rules.md` and `platforms/` at the kit root.)
2. Read `store/store-profile.md`. If it does not exist, run `store-setup` first.

## 1. Pull the data (last full week, Monday–Sunday, store time zone)
- **Shopify:** ShopifyQL through `~~store platform`: sessions by referrer source, device and landing page; orders; conversion funnel (sessions → added to cart → reached checkout → orders); abandoned checkouts.
- **Etsy:** Shop Manager → Stats: visits, sources, conversion, orders, revenue; listing-level views and favorites.
- **WooCommerce:** WooCommerce → Analytics (orders, revenue, products), plus the site's analytics tool for sessions and sources.
- Orders with line items, discounts and shipping, for profit.

Save the raw exports in `store/reports/<week>/`. Do the math in a script.

## 2. Compute
- Sessions by source, conversion rate, orders, average order value, revenue.
- **Profit:** run each order through `margin-check` values (product cost, shipping, fees, discounts), then subtract the week's share of overhead (plan, apps, hosting) for net profit.
- Top 5 products by revenue and by profit. Products with views but no sales.
- Content: posts, reach, link clicks, sessions from social. Creator posts and their results.
- Change versus last week, and versus the goal in the profile.

## 3. Sanity checks
- **Bot traffic:** many "add to cart" events from a single source, or with no session depth, are often automated. Check sessions by source and device, and report human-looking funnels separately when bots distort them.
- **Test orders:** exclude them.
- **Small numbers:** under about 100 sessions, conversion rates swing a lot. Say so rather than drawing big conclusions.

## 4. Recommend three changes
Tie each change to the bottleneck the data shows:
- **Too few sessions:** a traffic problem, so content and creators.
- **Sessions but few carts:** a product-page problem (photos, price, delivery clarity).
- **Carts but few checkouts:** shipping costs or delivery dates revealed late, or trust.

## Output
```
**Week of <date>** vs last week · vs goal
Sessions <n> (<±%>) · Conversion <x%> · Orders <n> · AOV <$> · Revenue <$> · Profit <$> (net <$>)
Top sources: … · Top products: …
What the data says: <2–3 lines>
Next week: 1) … 2) … 3) …
```
If the owner will share it, offer the same as a page or document.
