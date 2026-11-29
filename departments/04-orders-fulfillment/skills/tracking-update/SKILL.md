---
name: tracking-update
description: >
  This skill should be used when the user asks "where is order X", "are any shipments late", "did
  tracking sync", "mark orders as shipped", "send delay notices", or for the daily shipping check.
  It scans open orders for missing tracking, late dispatch, stuck parcels and missed delivery
  estimates, and keeps customers informed before they have to ask.
metadata:
  version: "0.1.0"
---

# Tracking update

No silent delays. Every open order has tracking within the processing time, and every late parcel gets a heads-up before the customer asks.

## Before you start
1. Load the `house-rules` skill: rules plus platform notes. (Folder version: `house-rules.md` and `platforms/` at the kit root.)
2. Read `store/store-profile.md`. If it does not exist, run `store-setup` first.

## Daily scan
For every paid order that isn't delivered:

| Check | Rule | Action |
|---|---|---|
| Shipped on time? | Past the processing time with no tracking | Check the supplier order status. Chase the supplier through the app's message feature. Add to the brief. |
| Tracking synced? | The supplier has tracking but the store order doesn't | Sync it from `~~supplier app`, or add the tracking manually to the store order; this emails the customer. Etsy: mark the order shipped with the tracking number. |
| Moving? | No carrier scan for 5+ days (7+ for international) | Flag it as stuck. Check the carrier page for exceptions (address problem, customs). |
| On time? | The estimate now falls after the delivery window promised at checkout | Send a delay notice (below). |
| Delivered? | The carrier shows delivered | Mark it delivered. Hand to Customer Desk for a review request in 5–7 days. |

## Delay notices
- Use `store/templates/delay-notice.md`.
- If the template is approved, sending it is routine. Otherwise draft it and ask.
- Give the new estimate as a range, plus the option to wait or ask for a refund. The owner issues refunds.
- Send one notice per delay. Don't send a new notice every day.

## Holiday season
Compare each open order's estimate with the holiday date the customer likely needs. Flag orders that will miss it, so the owner can decide on an upgrade or a heads-up.

## Output
- Counts: in transit, delivered today, late, stuck, missing tracking.
- An exceptions table: order | first name | issue | days | action taken or needed.
- The delay notices sent or drafted.
