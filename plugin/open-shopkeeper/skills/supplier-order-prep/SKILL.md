---
name: supplier-order-prep
description: >
  This skill should be used when the user says "prepare the supplier order", "order it from the
  supplier", "fulfill this order", "push orders to DSers/Printful/AliDropship", or after
  new-order-check clears an order. It prepares the supplier order up to the payment step, re-checks
  cost and shipping, and hands the pay click to the owner.
metadata:
  version: "0.1.0"
---

# Supplier order prep

Get each paid order ready at the supplier, correct and on time. Stop at the pay button. The owner places and pays every supplier order.

## Before you start
1. Load the `house-rules` skill: rules plus platform notes. (Folder version: `house-rules.md` and `platforms/` at the kit root.)
2. Read `store/store-profile.md`. If it does not exist, run `store-setup` first.

## Steps

1. **Open the order** in `~~supplier app` (DSers, AutoDS, Spocket, CJ, AliDropship, Printful, Printify and similar). Print-on-demand apps often submit orders automatically. In that case, just verify them (step 6).

2. **Check that the variant matches** (size, color, quantity) the customer's order. If the supplier mapping is wrong, fix the mapping, then re-check.

3. **Re-check cost.** Compare today's unit cost and shipping cost with `store/products-watch.csv`. If the order now falls below the margin floor, still prepare it, but flag it. Suggest `margin-check` and a price review for future orders.

4. **Shipping method.** Choose the cheapest method whose delivery estimate (processing plus transit) still meets the date promised at checkout. If none does, say so and suggest a faster option with its cost.

5. **Address and notes.**
   - Format the address the way the supplier expects.
   - Add the customer's phone if the supplier needs it. If the order lacks one, ask the customer; never invent one.
   - Add a "no invoice or price in package" note where the supplier allows it.
   - Add any gift message.

6. **Stop before payment.** Tell the owner:
   - the supplier order total (product plus shipping)
   - the expected profit on this order
   - the exact steps to pay ("Supplier app → Orders → Awaiting payment → select order → Pay")

   If the supplier shows an error (incomplete address, out of stock), fix what you can, then explain the rest.

7. **After the owner pays**, confirm the supplier shows the order as paid or processing. Record the supplier order number on the store order (a note or metafield).

## Out of stock at the supplier
Hand to `backup-supplier`. If no backup can meet the date, draft a message for the customer offering a wait or a refund. The owner issues any refund.

## Output
For each order: the supplier, total cost, profit, shipping method and estimate, status (ready to pay, paid, or blocked + reason), and the owner's click list.

## Never
- Click pay, enter card details, or type supplier account codes.
- Change the customer's address without the customer's confirmation.
