# Workflow: from order to delivered

**Department:** Orders & Fulfillment. **Agent:** `fulfillment-lead`. **Typical time:** 10 minutes per order, plus the owner's pay click. Run it daily with the morning brief.

```
new-order-check → supplier-order-prep → [owner pays] → tracking-update (daily) → delivered → hand off for review request
```

| Step | Skill | What happens | Done when |
|---|---|---|---|
| 1. Check | `new-order-check` | Risk, payment, address, discount, gift note | The order is marked clear, or held with a reason |
| 2. Prepare | `supplier-order-prep` | Supplier order drafted in `~~supplier app`: variant, shipping method and address checked, cost and margin re-checked | The draft is ready, stopped before payment |
| 3. Pay | owner | The owner reviews the total and clicks pay | The supplier shows the order as paid or processing |
| 4. Ship | `tracking-update` | Tracking syncs back; the order is marked fulfilled or shipped; the customer gets the shipping email | Tracking is visible on the order |
| 5. Watch | `tracking-update` | Daily scan for stuck or late shipments; send proactive delay notices | No silent delays |
| 6. Delivered | — | Mark delivered; hand to Customer Desk for an honest review request after 5–7 days | Logged |

## Checkpoints
- If the supplier needs information the order lacks (phone number, apartment number), ask the customer through `order-status-reply`. Don't make it up.
- If a supplier's cost rose since listing, re-run `margin-check`. A loss on one order isn't a reason to cancel. Tell the owner and fix the price for future orders (with a yes).
- High-risk orders: hold, and tell the owner. They decide whether to cancel or refund. Claude never does either.
