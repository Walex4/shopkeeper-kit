---
name: creator-follow-up
description: >
  This skill should be used when the user asks "did the creator post", "follow up with creators",
  "check on gifted products", "repost the creator's video", "reply to the creator's review", or
  for the weekly creator check. It tracks each gifted creator from shipped to delivered to posted,
  sends the single follow-up, and reshares content with credit and disclosure.
metadata:
  version: "0.1.0"
---

# Creator follow-up

Close the loop with every gifted creator: delivered, one check-in, thanks and reshare when they post. Stop politely when they don't.

## Before you start
1. Load the `house-rules` skill: rules plus platform notes. (Folder version: `house-rules.md` and `platforms/` at the kit root.)
2. Read `store/store-profile.md`. If it does not exist, run `store-setup` first.
3. Read `store/creators.csv` and `store/templates/creator-follow-up.md`.

## Weekly check
For each creator with status `accepted` or later:

| State | Action |
|---|---|
| Shipped, not delivered | Check tracking (`tracking-update`). If it's late, tell the creator once, with the new date. |
| Delivered, under 5 days | Nothing. Let them use it. |
| Delivered, 5+ days, no post, no nudge yet | Send the single follow-up from the approved template. Record the date. |
| Nudged, no reply after 7 more days | Mark `closed – no post`. No more messages. |
| Posted | See below. |

## When they post
1. Check the disclosure. If it's missing, ask them once, politely, to add "received free" or the platform's label. Don't reshare until they do.
2. Thank them once, in one line.
3. **Reshare:** if the terms they accepted cover reposting, reshare with credit (tag plus "received free"). Otherwise, ask once.
4. **Review on the store:** if they left a review on the store or a reviews app, add a public reply noting it was received free (`review-reply`). That reply needs a yes.
5. **Record:** content link, date, and any measurable results (link clicks, a discount code's uses).

## Rules
- One follow-up per creator, ever, unless the owner says otherwise.
- Never ask them to change an honest opinion, or to delete a critical post.
- Never send creator contact details or addresses outside the store's tools.

## Output
Pipeline counts (accepted, shipped, delivered, posted, closed), the messages sent or drafted today, and reshare drafts waiting for a yes.
