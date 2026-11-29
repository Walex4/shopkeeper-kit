---
name: morning-brief
description: >
  This skill should be used when the user says "good morning", "morning brief", "what's going on
  with the store", "status check", "any updates", "what's next", or for a scheduled daily summary.
  It pulls overnight orders, pending approvals, sale status, inbox items, shipping exceptions, stock
  risks, today's scheduled posts and upcoming deadlines into one short brief with a recommended focus.
metadata:
  version: "0.1.0"
---

# Morning brief

One short message that tells the owner what happened, what needs them, and what to focus on today.

## Before you start
1. Load the `house-rules` skill: rules plus platform notes. (Folder version: `house-rules.md` and `platforms/` at the kit root.)
2. Read `store/store-profile.md`. If it does not exist, run `store-setup` first.
3. Read `store/approvals.md`, the last 24 hours of `store/logs/action-log.csv`, and the key dates.

## Gather (keep each check quick)
1. **Orders since the last brief:**
   - count, revenue and estimated profit (use `margin-check` numbers from `products-watch.csv`)
   - any held orders (`new-order-check`)
   - supplier orders waiting for the owner to pay
2. **Approvals:** the open items in `store/approvals.md`, oldest first.
3. **Sale status:** any discount that's active, scheduled or just ended, re-read from `~~store platform`. Whether the banner is live or the theme copy is still unpublished.
4. **Inbox:** urgent items and the waiting drafts (`inbox-triage` summary).
5. **Shipping:** late, stuck or untracked orders (`tracking-update` exceptions).
6. **Stock and suppliers:** low or out-of-stock best sellers, single-source products, price jumps.
7. **Today's content:** posts and pins scheduled today, and anything that failed to publish.
8. **Deadlines** in the next 7 days (`deadline-watch`).
9. **Traffic pulse:** sessions yesterday versus the 7-day average, and the top source.

## Write the brief
Keep it to 15 lines or fewer, in this order:

```
**Needs you** (do these first)
1. <exact action + where to click> — <why / deadline>
2. …

**Yesterday:** <orders> orders · <revenue> · ~<profit> profit · <sessions> sessions (<vs avg>)
**Sale:** <status + time left>  ·  **Inbox:** <urgent> urgent, <drafts> drafts waiting
**Shipping:** <late/stuck count or "all on track">  ·  **Stock:** <risk or "OK">
**Posting today:** <list or "nothing scheduled">
**Coming up:** <date> <deadline>; …
**Today's focus:** <one recommendation tied to the current goal>
```

## Rules
- Lead with what needs the owner. If nothing does, say so.
- Use first names only. No customer contact details.
- Don't pad the brief. Leave out sections with nothing to report, or give them a few words.
- If a check failed or wasn't possible (a tool was down, or a channel such as social DMs is only reachable in the browser), name the unchecked channel in a few words. Never imply the inbox is empty when only part of it was checked.
- Run at another time of day, it covers "since the last brief" and "tomorrow" in place of "yesterday" and "today".
- Supplier orders the owner has already paid aren't "needs you" items. Check the supplier status before listing them.
