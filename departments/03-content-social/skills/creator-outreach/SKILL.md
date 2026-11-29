---
name: creator-outreach
description: >
  This skill should be used when the user asks to "find creators", "find influencers", "gift
  products to creators", "start an influencer program", "DM creators", or "who should we send
  samples to". It shortlists small creators who fit the store, drafts first messages from the
  approved template, and tracks everyone in creators.csv.
metadata:
  version: "0.1.0"
---

# Creator outreach

Find a few small creators whose audience is exactly the store's buyer, offer an honest free product, and track it. Use quality over count.

## Before you start
1. Load the `house-rules` skill: rules plus platform notes. (Folder version: `house-rules.md` and `platforms/` at the kit root.)
2. Read `store/store-profile.md`. If it does not exist, run `store-setup` first.
3. Read `store/creators.csv`, so you never contact the same person twice.
4. Read `store/templates/creator-first-dm.md`.

## 1. Shortlist
- **Look for** 1k–50k followers in the store's niche, with an audience mostly in the store's main market.
- **Check fit by looking at recent posts:**
  - Do they show products like ours?
  - Do they disclose gifted or sponsored posts? Required. Skip anyone who hides it.
  - Do comments look real (questions and conversation, not only emoji spam)?
  - Is their engagement healthy for their size?
  - Is their content safe for the brand?
- **Note** one specific post or topic per creator for the first message.
- Shortlist 5–10 at a time. Record them in `creators.csv` with status `shortlisted`.

## 2. Pick what to send
Pick one product per creator that suits their content, with a healthy margin and fast delivery. Gifting costs money (product plus shipping), so include the cost in the approval request.

## 3. Draft the first message
- Use the template. Keep it to 1–3 confident sentences:
  - who you are
  - why them (the specific post)
  - the offer (one free product, no strings attached)
  - the ask ("if you share it, mark it as received free")
- Sign off with the profile's sign-off.
- Don't ask for a positive review, don't offer money for a good review, and don't dictate captions.
- First messages are Ask first. Show the drafts with the creator shortlist; send only the approved ones.

## 4. When a creator says yes
- Ask for the shipping details in the same thread, and only there. Never copy them into reports.
- Hand off to `gift-codes` (a 100% off, single-use code for that product) or to the owner for a gift order. The owner places and pays any order.
- Set expectations with dates: the estimated delivery window, and when you'll check in.
- Update `creators.csv`: accepted, product, order reference, shipped date.

## Output
The shortlist table (handle | followers | niche | why | product | cost), the drafted messages, and the approvals needed.

## Never
- Buy followers, use engagement pods, or contact creators with mass copy-paste DMs.
- Gift more than the owner approved.
- Send more than one follow-up (that's `creator-follow-up`).
