---
name: sale-launcher
description: >
  This skill should be used when the user says "run a sale", "set up Black Friday", "create a
  discount", "launch a promotion", "how deep can we discount", "switch to the Cyber Monday price",
  "extend the sale", or "end the sale". It plans a profitable sale, schedules the discount and
  banner to switch on and off by themselves, and wraps up afterwards on Shopify, Etsy or WooCommerce.
metadata:
  version: "0.1.0"
---

# Sale launcher

Run sales that make money, start and stop on time without anyone flipping switches, and never mislead shoppers.

## Before you start
1. Load the `house-rules` skill: rules plus platform notes. (Folder version: `house-rules.md` and `platforms/` at the kit root.)
2. Read `store/store-profile.md`. If it does not exist, run `store-setup` first.
3. List the active and scheduled discounts on `~~store platform`. A new sale must not collide with them.

## 1. Choose the depth
- Pick the products: the whole catalog, a collection, or a list. When it's a collection, list what's in it: every product's status and stock. Drafts in a sale collection are harmless. Live products that are out of stock, or that can't arrive by the promised date, should come out of the sale.
- Run `margin-check` for each product (CSV mode). The safe depth is the lowest `max_discount_pct` among the included products, rounded down to a clean number (10, 15, 20, 25).
- If one product drags the depth down, leave it out of the sale rather than lowering the floor.
- Match the depth to the goal in the profile. "First sale, break even is fine" allows a deeper discount than "protect margin".
- A later tier (for example, deeper for the final 48 hours) is a separate discount that starts when the first one ends. Plan it now; announce it only when it starts.

## 2. Write the plan
In one short message:
- name and depth
- start and end, as dates and times in the store's time zone
- products included and excluded
- profit per order at the sale price for the top 3 sellers
- how it shows: automatic, or code
- banner text, and the email and social plan
- what switches on and off by itself

Then ask for a yes. Nothing is created before it.

## 3. Schedule it (after the yes)
- **Shopify:**
  - Create an automatic discount (percentage, on the chosen collection or products) with `startsAt` and `endsAt`. Check `combinesWith` against existing discounts.
  - Re-read it and confirm the status is SCHEDULED.
  - For a later tier: shorten the first discount's end to the tier's start, and create the second discount. Re-read both.
- **Etsy:**
  - Shop Manager → Marketing → Sales and discounts → create a sale with the percentage, the listings and the dates.
  - Confirm it appears as scheduled.
- **WooCommerce:**
  - For a dated sale with no code: on each product (and each variation of variable products), set the sale price and click "Schedule" to set the start and end dates. Dates are whole days in the site's time zone. Log every product in `store/logs/price-change-log.csv`.
  - Bulk edit can set sale prices on many products at once but has no dates: the sale starts immediately and stays on. Only use it if the owner agrees, and create a reminder to remove the sale prices at the end.
  - Or use a coupon if "use code X" is acceptable. Coupons have an expiry date but no start date, so create the coupon when the sale starts.
  - Automatic cart discounts need an extension. Check one is installed before writing "no code needed".
  - On the first and last day, check a product page: scheduled prices switch with WordPress's scheduled tasks, which can run late on a quiet site.

## 4. Show it
- Banner: hand to `theme-change` for a time-boxed banner or section on a theme copy. The owner publishes the copy. On Etsy, draft the shop announcement and sale message instead.
- Feed: run `shopping-feed-check` to confirm the Google promotion syncs and is approved.
- Social and email: hand to `content-lead`. Captions use the percentage ("20% off everything this weekend"), not prices. Marketing email goes only to subscribers who opted in, and sending needs a yes.

## 5. Watch
Each morning during the sale, `morning-brief` confirms:
- the discount is ACTIVE
- the banner is visible (or not yet published)
- orders at the sale price
- customer questions about the sale

## 6. Wrap up (the day after the end)
- Confirm the discount shows EXPIRED or ENDED, and the banner is hidden.
- WooCommerce: open a few product pages and confirm the sale prices reverted (and remove any bulk-edit sale prices by hand). Log the reversions.
- Write a recap in `store/logs/action-log.csv`: orders, revenue, profit, the best product, what to repeat next time.

## Never
- Raise prices before a sale to fake a bigger discount, or invent a compare-at price.
- Use countdowns or "only today" lines that aren't true.
- Extend a sale without a yes. That's a discount change.
