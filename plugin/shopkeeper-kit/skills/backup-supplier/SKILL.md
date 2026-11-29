---
name: backup-supplier
description: >
  This skill should be used when the user says "my supplier is out of stock", "find another
  supplier", "back up my best sellers", "supplier raised the price", "shipping is too slow from
  this supplier", or when a product needs a second source. It finds and compares alternative
  suppliers on cost, shipping time, rating, stock and match.
metadata:
  version: "0.1.0"
---

# Backup supplier

Make sure no best seller depends on a single supplier, and replace a failing supplier quickly without surprising customers.

## Before you start
1. Load the `house-rules` skill: rules plus platform notes. (Folder version: `house-rules.md` and `platforms/` at the kit root.)
2. Read `store/store-profile.md`. If it does not exist, run `store-setup` first.
3. Read `store/products-watch.csv` for the current primary and backup suppliers.

## Triggers to watch
- A supplier shows low stock or none.
- The unit cost rose enough to break the margin floor.
- Shipping times slipped past the store's delivery promise.
- The supplier changed the product: different material, size or photos.
- The supplier's rating dropped, or complaints rose.

## Steps

1. **Pin down the product.** Note the exact spec (dimensions, material, variants, packaging) and the main photo. Use these to search; don't rely on the title alone.

2. **Search 2–3 alternatives.** Use `~~supplier app` image search and keyword search, and other approved supplier apps. Prefer:
   - warehouses in the main market (faster shipping)
   - suppliers rated 4.5+ with real order history
   - matching variants

3. **Compare** in a table: supplier | unit cost | shipping cost | processing + transit days to the main market | rating | orders | stock | variant match | photo match. Run `margin-check` with each one's cost.

4. **Pick the best backup.** Write it in `store/products-watch.csv` as the backup supplier.

5. **If switching now** (the primary has failed):
   - Ask the owner first. A supplier switch needs a yes.
   - After the yes, map the variants in `~~supplier app`, then check the next order routes to the new supplier.
   - If the new supplier ships slower, update the delivery estimate on the product page. That's a live copy change, so it needs a yes too.

6. **If no good backup exists:** mark the product "single source" in the watch list and add it to the morning brief's risk list.

## Out-of-stock handling
If a product hits zero stock with no backup, propose hiding or unpublishing it. That's Ask first. Never leave a product live that can't be fulfilled within the stated time.

## Output
- the comparison table, with a recommendation
- which yes the owner needs to give (switch supplier, update delivery copy, hide product)
