---
name: approvals-list
description: >
  This skill should be used when the user asks "what needs my approval", "what's waiting for me",
  "anything left", "what do I need to do", or whenever any department needs the owner's yes. It
  keeps one list of pending decisions in store/approvals.md, asks them in batches with the exact
  change and impact, records the answers, and makes sure nothing is acted on without a clear yes.
metadata:
  version: "0.1.0"
---

# Approvals list

One place for every decision waiting on the owner, asked clearly and recorded. Nothing in the Ask-first tier happens without it.

## Before you start
1. Load the `house-rules` skill: rules plus platform notes. (Folder version: `house-rules.md` and `platforms/` at the kit root.)
2. Read `store/store-profile.md`. If it does not exist, run `store-setup` first.
3. Open `store/approvals.md`. Create it if it's missing, with the table below.

## The list
```markdown
| # | Added | Dept | Decision needed | Exact change | Cost / impact | Deadline | Link | Answer | Answered on |
|---|---|---|---|---|---|---|---|---|---|
```

- **Exact change** is specific enough to act on with no follow-up questions: "Create automatic discount: 15% off collection 'Gifts', Nov 27 00:00 – Nov 30 23:59 store time."
- **Cost / impact** is money out, profit per order, or who sees it.
- **Never-tier items** (paying a supplier order, issuing a refund) go on the list as "Owner action", with the click path, not as a yes/no.

## Asking
- Batch the open items into one message, grouped by urgency. Use a multiple-choice question where the interface allows (Yes / No / Edit).
- Recommend an answer when there is a clear best one, with one line on why.
- Don't re-ask an item the owner has already answered. Don't treat silence as a yes.

## Recording
- Write the answer and the date into the table. A "yes" applies to that exact change only, not to similar future changes.
- Hand approved items back to the owning department. When the action is verified, mark it done in the action log.
- Items open past their deadline: mark them expired and tell the owner what was missed, if anything.

## Output
The batch question, or, after the owner answers, a one-line summary per item: approved, rejected or edited, and who's acting.
