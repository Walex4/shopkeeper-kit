---
name: shopping-feed-check
description: >
  This skill should be used when the user asks to "check Google Shopping", "fix Merchant Center
  errors", "why are my products disapproved", "is my promotion approved", "check my product feed",
  or after any sale, price or shipping change. It audits the Google Merchant Center feed and
  promotions for a Shopify, Etsy or WooCommerce store and fixes issues at the source.
metadata:
  version: "0.1.0"
---

# Shopping feed check

Keep products eligible for free Google Shopping listings, and keep promotions approved. Fix problems in the store's product data, which is the source of truth, not by editing the feed by hand.

## Before you start
1. Load the `house-rules` skill: rules plus platform notes. (Folder version: `house-rules.md` and `platforms/` at the kit root.)
2. Read `store/store-profile.md`. If it does not exist, run `store-setup` first.
3. Open `~~shopping feed` (Google Merchant Center), signed in by the owner, or use a connector if one is available.

## Steps

1. **Products overview.** Count products that are approved, limited, disapproved and pending. List the top issues by number of products affected.

2. **Common issues and fixes:**

   | Issue | Fix at the source |
   |---|---|
   | Price mismatch | Check for a stale price or a sale price not syncing; trigger a resync from the platform's Google app |
   | Availability mismatch | Stock out on the site but in stock in the feed: check inventory tracking and resync |
   | Missing GTIN or brand | For unbranded or custom goods, set the "custom product" option (identifier exists = no); never invent a GTIN |
   | Image issues (text overlay, watermark, too small) | Use a clean main image; put lifestyle shots second |
   | Shipping or tax missing | Set shipping in Merchant Center to match the site's shipping promise |
   | Misrepresentation or policy | Check that the contact info, returns policy and shipping policy are visible on the site; flag this to the owner, since it can be account-level |
   | Restricted product | Tell the owner. Some products need extra certification or can't be listed. |

3. **Promotions.** List the promotions with their status: approved, pending, disapproved or expired.
   - **Shopify:** automatic discounts usually sync as promotions through the Google & YouTube app. Check that they appear.
   - **Etsy and WooCommerce:** create the promotion manually in Merchant Center only after the owner approves the sale.
   - **Dates:** promotion times use the time zone the form shows. Convert from the store's time zone.
   - **Edits:** an edited promotion goes back into review. Check again later and note it in the brief.

4. **Fix what you can.** Fixing a product data field on a draft or hidden product is a free action. On live products, data fixes that don't change price or claims (alt text, GTIN exemption, category) are fine to make. Price changes need a yes.

5. **Never turn on** Merchant Center features that change prices or create discounts automatically (such as automated discounts) without the owner's yes.

## Output
- **Health line:** "X approved, Y limited, Z disapproved; promotions: …"
- **Fixed:** what you changed.
- **Needs the owner:** account-level warnings, policy issues, price decisions.
- **Re-check:** a date to look again, added to deadlines.
