---
name: deadline-watch
description: >
  This skill should be used when the user asks "what deadlines are coming up", "when is the last
  day to order for Christmas", "remind me to file sales tax", "when does the sale end", "what's
  due this week", or for the weekly deadline refresh. It calculates holiday order-by dates from real
  supplier and shipping times, tracks sale, tax, platform and creator dates, and sets reminders.
metadata:
  version: "0.1.0"
---

# Deadline watch

Nothing important sneaks up on the owner. Every date is calculated from real numbers, written in the store's time zone, and has a reminder.

## Before you start
1. Load the `house-rules` skill: rules plus platform notes. (Folder version: `house-rules.md` and `platforms/` at the kit root.)
2. Read `store/store-profile.md`. If it does not exist, run `store-setup` first.

## What to track
| Type | How to get the date |
|---|---|
| Holiday order-by date | For each supplier route: the holiday date minus the worst-case transit days minus the worst-case processing days minus a buffer of 2 days. Use the latest supplier and carrier data, not last year's. Write one date per main market. |
| Sale start and end | From the scheduled discounts on `~~store platform` (re-read them; don't trust memory) |
| Theme or banner publish-by | 24 hours before a sale starts, if the theme copy isn't published |
| Sales tax / VAT filing | From the owner (in the profile's key dates). Remind; never file. Claude doesn't give tax advice. |
| Platform notices | Policy deadlines, account verifications, payout holds, app billing changes found by `inbox-triage` |
| Chargeback or case response | The deadline shown by the platform (`return-refund-draft`) |
| Creator dates | The content due date and nudge date from `creators.csv` |
| Review requests | 5–7 days after delivery |
| Renewals | Domain, plan, apps, if the owner lists them |

## Steps
1. Refresh every date above for the next 30 days. Write them into the profile's "Key dates" table, with the owner action needed.
2. **Holiday order-by date:** once it's set, tell Storefront and Content. Site copy and captions may mention it as an estimate ("order by Dec 10 for delivery before Christmas, in most cases"). If the date changes later, hand the change to `site-copy` so every page, post, banner and policy that mentions it changes together.
3. **Reminders:** if scheduled tasks are available, create a reminder for each owner-action date (the day before, at the start of their day). Otherwise, list them at the top of each morning brief for the 3 days before.
4. **Missed or at-risk dates:** flag them in the next brief with what can still be done.

## Output
A table sorted by date: date | what | days left | owner action | reminder set (yes/no).
