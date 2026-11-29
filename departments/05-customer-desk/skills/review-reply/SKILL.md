---
name: review-reply
description: >
  This skill should be used when the user asks to "reply to reviews", "respond to a bad review",
  "thank customers for reviews", "ask customers for reviews", or when a new product review arrives.
  It drafts honest public replies, handles negative reviews constructively, adds disclosures for
  gifted reviewers, and keeps review requests within platform and consumer-protection rules.
metadata:
  version: "0.1.0"
---

# Review reply

Treat reviews as public conversations: thank people specifically, fix problems visibly, and never manipulate ratings.

## Before you start
1. Load the `house-rules` skill: rules plus platform notes. (Folder version: `house-rules.md` and `platforms/` at the kit root.)
2. Read `store/store-profile.md`. If it does not exist, run `store-setup` first.
3. Read `store/templates/review-thanks.md` and `store/creators.csv` (to spot reviewers who received the item free).

## Replying

| Review | Reply |
|---|---|
| 5★ / 4★, no issue | A one-line thanks that mentions something specific from the review. Use the approved template if there is one. |
| 4★ / 3★ with an issue | Thank them, acknowledge the issue, say what you changed or will do. Offer help privately (on Etsy, through Etsy Messages). |
| 1★ / 2★ | Stay calm and brief. Acknowledge, apologize for the experience (not with excuses), give a concrete fix, and invite them to reply. Hand the fix to `return-refund-draft` if it involves a refund. |
| From a gifted creator | Add a note that the item was received free (for example, "Thanks, Sam! (Received free as part of our creator program.)"). |
| Clearly fake, abusive or a competitor | Don't argue publicly. Report it through the platform's process. Tell the owner. |

**Approval:**
- Public replies are Ask first, unless they use an approved template.
- Etsy allows one public response per review, and it's permanent, so always get a yes there.

## Asking for reviews
- Ask every customer the same way, after delivery (5–7 days). Never ask only the happy ones.
- Ask for an honest review. Never offer a discount, gift or entry in exchange for one, and never for a positive one in particular.
- Don't write reviews as the owner, staff or friends. Don't import supplier or marketplace reviews as the store's own.
- Never hide, delay or filter out negative reviews. Don't turn on reviews-app features that do this.

## Output
Drafted replies (review excerpt → reply), the ones sent with approved templates, and any reports filed or to file.
