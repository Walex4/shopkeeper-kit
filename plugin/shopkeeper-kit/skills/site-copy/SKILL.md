---
name: site-copy
description: >
  This skill should be used when the user asks to "write my home page", "write a gift guide",
  "write collection descriptions", "update the announcement bar", "write an FAQ", "write my about
  page", "improve my shipping page", or needs any on-site words for a Shopify, Etsy or WooCommerce
  store, apart from product listings.
metadata:
  version: "0.1.0"
---

# Site copy

Write the words shoppers read between landing and checkout. They should be clear, accurate and in the store's voice.

## Before you start
1. Load the `house-rules` skill: rules plus platform notes. (Folder version: `house-rules.md` and `platforms/` at the kit root.)
2. Read `store/store-profile.md`. If it does not exist, run `store-setup` first.
3. Read the current page, if one exists, plus the brand voice and the words to avoid in the profile.

## What you write

| Piece | Shape |
|---|---|
| Home hero | A headline of 8 words or fewer, one supporting line, one button label. Speak to the main buyer and moment. |
| Announcement bar | Under 70 characters. One offer or one promise. Use a sale message only while the sale is live (`theme-change` can time-box it). |
| Collection description | 1–2 sentences for shoppers. Add a short SEO paragraph below the products if the theme supports it. |
| Gift guide | A title with the buyer and occasion, a 2-line intro, then 6–10 products in price bands, one honest line each, and a link to each product. |
| FAQ | The questions customers actually ask (check `~~inbox` for the top 10), answered in 1–3 sentences from the store's policies. |
| About | Who runs the store and why, in plain words. No invented founder story. |
| Shipping / returns | Mirror the real settings and policy: processing time, transit estimates by region, return window and who pays return shipping. |
| Etsy shop | Shop announcement, about section and policies, in Etsy's fields. |

## Rules
- Facts come from the store profile, platform settings and policies. If a fact is missing, ask. Don't fill it in yourself.
- Delivery is always an estimate. Never write "guaranteed".
- No prices in evergreen copy, since they go stale. Product pages show prices.
- No fake social proof ("loved by 10,000 customers") unless the number is real and current.
- Add an SEO title (60 characters or fewer) and a meta description (155 characters or fewer) for new pages.

## When a fact changes everywhere
When a date, promise or policy changes (for example, a holiday order-by date or a delivery estimate), find every place it appears before you change any of them:
1. Search the policies, every page, every blog post (gift guides especially), the FAQ, product descriptions, the announcement bar and timed banners in the theme, scheduled social posts and email templates.
2. List what you found, with the old and new wording, and get one yes for the whole set.
3. Change them together, re-open each one to check, and log each change in `store/logs/action-log.csv`.
A shopper who reads two different dates trusts neither.

## Saving
- **New page or section:** create it as a draft or hidden page, or put it in a theme copy (`theme-change`).
- **Live page or live announcement bar:** show the old text next to the new text, then wait for a yes.

## Output
The copy, ready to paste. Say where it goes (page, section or field), the draft link if one was created, and what needs a yes.
