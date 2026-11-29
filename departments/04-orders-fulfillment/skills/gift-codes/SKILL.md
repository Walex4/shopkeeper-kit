---
name: gift-codes
description: >
  This skill should be used when the user asks to "create a gift code", "make a free product code
  for a creator", "send a replacement for free", "make a make-good coupon", or when creator-outreach
  or customer desk needs a single-use code. It creates tightly limited codes so a gift can't be
  reused, shared or stacked.
metadata:
  version: "0.1.0"
---

# Gift codes

Create codes that do exactly one job: one person, one product, one use, a short expiry.

## Before you start
1. Load the `house-rules` skill: rules plus platform notes. (Folder version: `house-rules.md` and `platforms/` at the kit root.)
2. Read `store/store-profile.md`. If it does not exist, run `store-setup` first.

## Settings checklist
Always:
- **Value:** 100% off (a gift) or a set % or amount (a make-good).
- **Applies to:** only the specific product or variant.
- **Usage limit:** 1 total use, and 1 per customer.
- **Customer:** limited to the recipient's email where the platform supports it.
- **Combines with:** nothing (no stacking with sales or other codes).
- **Expiry:** 14–30 days.
- **Code:** random and hard to guess (for example, `GIFT-7KQ2M9XA`). Never the creator's name or a simple word.
- **Shipping:** if the gift includes free shipping, use the platform's free-shipping option restricted the same way, or a 100% code with free-shipping eligibility.

## By platform
- **Shopify:** create a discount code (amount off products) with the product, usage limits, customer eligibility and end date. Re-read it to confirm.
- **WooCommerce:** create a coupon: percentage discount 100, products = the item, usage limit per coupon 1, usage limit per user 1, limit usage to 1 item (otherwise every unit of that product in the cart is free), allowed emails = the recipient, an expiry date, and individual use only. Shipping is still charged unless a free-shipping method that accepts coupons is set up; tell the owner which.
- **Etsy:** coupon options and limits change over time. Check the current limits in Sales and discounts. If a fully free order isn't possible, the owner places the order for the creator instead, and pays for it.

## Approval
Creating a code is a discount change, so it's Ask first. Show the settings in one line ("100% off <product>, 1 use, <first name>'s email only, expires <date>") and wait for a yes.

## Checking a code later
Platforms may keep showing a fully used code as "Active", because status follows the dates and not usage. Read the use count against the limit (on Shopify: `asyncUsageCount` and `usageLimit`). Report it as "used 1 of 1", not "active".

## After
- Send the code only to the recipient, through the existing conversation.
- Record the code (not the person's contact details) in `store/creators.csv` or the action log.
- When the code is used, confirm the order totals $0 for the product, and hand it to `new-order-check` and `supplier-order-prep` like any order.

## Output
The code's settings as created, a verified status, and where it was recorded.
