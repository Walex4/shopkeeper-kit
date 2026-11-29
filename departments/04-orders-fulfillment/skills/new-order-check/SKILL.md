---
name: new-order-check
description: >
  This skill should be used when the user says "we got an order", "check new orders", "is this
  order fraud", "is this order safe to ship", "review today's orders", or at the start of the daily
  fulfillment run. It checks each new order's payment, risk signals, address, discount and notes
  before anything is sent to a supplier.
metadata:
  version: "0.1.0"
---

# New order check

Catch problems before they ship: fraud, bad addresses, wrong discounts and missing details.

## Before you start
1. Load the `house-rules` skill: rules plus platform notes. (Folder version: `house-rules.md` and `platforms/` at the kit root.)
2. Read `store/store-profile.md`. If it does not exist, run `store-setup` first.

## For each new order
Pull it from `~~store platform`, then check:

1. **Payment.** Captured or authorized, not pending. On WooCommerce, "On hold" means the store is still waiting to confirm the payment (for example a bank transfer): don't fulfill it yet.

2. **Risk.** Read the platform's risk or fraud indicator first. Then look for these signals:
   - billing and shipping in different countries, or a known freight-forwarder address
   - several failed payment attempts before success
   - a first-time customer with an unusually large order, or many units of one item
   - a name, email or phone that doesn't match, or a throwaway email pattern
   - express shipping on a high-value order to a new address

   One signal alone is usually fine. Several together means hold the order and tell the owner.

3. **Address.** Complete street, unit, city, postcode and country. Add a phone number if the supplier or carrier needs one. If something is missing, ask the customer through `order-status-reply`. Never guess.

4. **Discount.** The right sale or code was applied (for example, the automatic sale discount, or a creator's gift code used by the right person). For single-use codes, confirm the use count now equals the limit.

5. **Notes.** Gift messages, delivery instructions, gift wrap. Carry them into the supplier order if the supplier supports them.

6. **Test or internal orders.** Recognize them (the owner's own email, test gateway) and label them, so they don't skew the numbers.

## Decide
- **Clear:** hand to `supplier-order-prep`.
- **Hold:** list the reasons in one line each, and add the order to the approvals list. The owner decides whether to proceed, cancel or refund. Claude never cancels or refunds.
- **Needs info:** draft the customer message, using a template if one is approved.

## First order or milestone
If this is the store's first order, or a milestone, say so at the top of the brief.

## Output
A table: order | first name | total | risk (low/med/high + reasons) | address OK | discount OK | decision. Customer contact details stay in the platform, never in the report.
