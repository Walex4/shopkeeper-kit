---
name: store-setup
description: >
  This skill should be used when the user says "set up my store", "start here", "onboard my shop",
  "get Open Shopkeeper running", "fill in my store profile", or when any other shop skill finds
  that store/store-profile.md does not exist yet. It creates the store working folder, fills in the
  store profile from connected tools, and asks the owner only for what the tools can't answer.
metadata:
  version: "0.1.0"
---

# Store setup

Goal: in one sitting, create a `store/` folder with a filled-in `store-profile.md`, empty logs and starter templates, so every department can work.

## Steps

1. **Load the house rules.** Use the `house-rules` skill. Setup itself is read-and-draft work, so nothing here needs approval except connecting tools, which the owner does.

2. **Create the store folder.** In the working folder the owner chose (a connected folder or project), create `store/` by copying the store template:
   - folder version of the kit: `store-template/`
   - plugin version: this skill's `assets/store-template/`

   Never overwrite an existing `store/` folder. If one exists, open its profile and fill gaps instead.

3. **Find the platform and tools.** Check which connectors are available (`~~store platform`, `~~email sender`, `~~inbox`, `~~social scheduler`, `~~shopping feed`, `~~supplier app`). If the store platform has no connector, use the browser with the owner signed in. Record what's connected under "Connected tools".

4. **Fill in the profile from data first.** Pull these before asking anything:
   - **Basics:** store name, URL, currency, time zone, plan.
   - **Catalog:** product count (active and draft), best sellers by revenue over the last 90 days, price range. If there's little or no revenue (a new store, or only $0 test and gift orders), rank by order count and say so. Don't present gift or test orders as best sellers.
   - **Shipping:** settings and delivery estimates shown on the site.
   - **Policies:** fetch only the refund and shipping policies (privacy and terms are long and not needed). Summarize each to three lines. Shipping policies often state the processing time, transit times and holiday order-by dates.
   - **Discounts:** any that are active or scheduled.
   - **Apps:** installed supplier or print-on-demand apps.
   - **Channels:** social profiles linked from the site footer.

5. **Look up fees, don't guess.** Find the payment and platform fees for the store's plan and country on the official pricing page. Write them in "Money" with the date checked.

6. **Ask the owner the rest in one round.** Use one message, or one multiple-choice set where the interface allows. Ask only what the tools couldn't answer, at most six questions. The usual gaps:
   - Margin floor and current goal (for example "first sale, break even is fine").
   - Sign-off name for outbound messages.
   - Who places supplier orders. The house rules require the owner, so confirm only how they want orders handed over.
   - Brand voice: three words, and words to avoid.
   - Routine replies Claude may send without asking (approved templates).
   - Holiday order-by date, if a season is coming up.

7. **Review the starter templates.** Show the owner the files in `store/templates/` with the store's details filled in. Mark a template `approved: yes` only when the owner says so.

8. **Run a first check.** Run `morning-brief` so the owner sees the kit working on their real data.

## Output

End with:
- the path to `store/store-profile.md`
- what was filled automatically, and what the owner answered
- which tools are connected, and which would help most if connected (one line)
- the first morning brief

## Re-running

When the owner changes platform, plan, suppliers or goals, re-run steps 4–6 for the changed sections only, and note the date at the top of the profile.
