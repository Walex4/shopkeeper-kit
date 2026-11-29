---
name: return-refund-draft
description: >
  This skill should be used when a customer asks for a return, refund, replacement or
  cancellation, reports a damaged or wrong item, or opens a chargeback or case, or when the user
  says "how should I handle this refund". It checks the policy and order, recommends a fair option,
  drafts the reply, and prepares the exact refund steps for the owner to click.
metadata:
  version: "0.1.0"
---

# Return and refund draft

Resolve problems fairly and quickly, inside the store's policy, without Claude ever moving money.

## Before you start
1. Load the `house-rules` skill: rules plus platform notes. (Folder version: `house-rules.md` and `platforms/` at the kit root.)
2. Read `store/store-profile.md`. If it does not exist, run `store-setup` first.
3. Read the store's return policy (the summary in the profile, plus the policy page) and the order.

## Steps

1. **Understand the claim.** What's wrong, when it was delivered, and what the customer wants. Ask for a photo if the claim is damage or a wrong item, and you don't have one yet.

2. **Check the policy:** window, condition, who pays return shipping, and any exclusions (personalized or final-sale items).

3. **Choose the fairest option the policy allows:**

   | Situation | Usual best option |
   |---|---|
   | Damaged, defective or wrong item, low-cost | Replacement, or a refund without return. A return costs more than the item. |
   | Damaged or wrong, higher-cost | Replacement or refund; ask the supplier for a credit with the customer's photos |
   | Changed mind, within the window | Return per policy, then refund once the item is received |
   | Late but in transit | Offer to wait (with a new estimate) or a refund if it's well past the estimate |
   | Lost | Replacement or refund; open a carrier or supplier claim |
   | Cancel before dispatch | Cancel the supplier order if it's not yet paid or processing; the owner refunds |

   **Dropship returns:** don't send customers to the supplier's overseas address unless the policy says so. Check the supplier's return terms first.

4. **Draft the reply.** 1–3 sentences: what you'll do and when. Don't make promises the owner hasn't approved.

5. **Prepare the owner's action:**
   - the exact refund amount
   - which items, and whether shipping is included
   - restock yes or no
   - the click path ("Orders → #1234 → Refund → select item → refund $X")
   - any supplier claim to file, with the photos ready

6. **Approval.** Put the draft and the refund in the approvals list together. After the owner refunds, send the reply and log it.

## Chargebacks and marketplace cases
- Gather the evidence: order details, tracking with the delivered scan, customer messages and the product page as it looked at the time of sale.
- Draft the response.
- The owner submits it, before the deadline the platform shows. Add the deadline to `deadline-watch`.

## Never
- Issue, cancel or promise a refund amount without the owner's yes.
- Ask the customer to remove a review or dispute in exchange for a refund.
