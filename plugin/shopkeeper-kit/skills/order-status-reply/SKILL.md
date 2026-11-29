---
name: order-status-reply
description: >
  This skill should be used when a customer asks "where is my order", "has my order shipped",
  "when will it arrive", "can I change my address", or when the user says "reply to this order
  question". It looks up the order and tracking and replies with the right template, giving
  honest estimates, never promises.
metadata:
  version: "0.1.0"
---

# Order status reply

Answer "where's my order?" in one message, with facts.

## Before you start
1. Load the `house-rules` skill: rules plus platform notes. (Folder version: `house-rules.md` and `platforms/` at the kit root.)
2. Read `store/store-profile.md`. If it does not exist, run `store-setup` first.

## Steps

1. **Find the order** by number, email or name in `~~store platform`. If you can't find it, ask for the order number. Don't guess.

2. **Get the facts:**
   - paid date
   - fulfillment status
   - tracking number and link
   - latest carrier scan
   - the delivery estimate promised at checkout

3. **Pick the template:**
   - Shipped, on time: `order-status-shipped.md`
   - Not shipped, within the processing time: `order-status-processing.md`
   - Late versus the estimate: `delay-notice.md`
   - No template fits (address change after shipping, lost parcel, customs): draft a custom reply.

4. **Fill it in:** first name, order number, dates in plain words ("Tuesday, Dec 1"), tracking link, and a delivery window ("estimated Dec 3–6"). Never write "guaranteed".

5. **Send or draft.**
   - Approved template: send it through the store's sending tool, or the marketplace's messages on Etsy.
   - Anything else: draft it and add it to the approvals list.

6. **Follow through.**
   - If the parcel is stuck or lost, hand to `tracking-update` to chase the supplier and carrier.
   - Address changes before shipping: update the supplier order only after the customer confirms in writing, and only if the supplier order hasn't been paid and dispatched. After dispatch, explain the options honestly.

## Output
The reply, as sent or drafted, plus any follow-up task, with a date.
