---
name: theme-change
description: >
  This skill should be used when the user asks to "change the theme", "add a banner", "add a sale
  section", "edit the home page layout", "fix something on my storefront", "add a countdown",
  "change colors or fonts", or any change to the storefront's design or layout on Shopify, Etsy or
  WooCommerce. It makes the change on a copy and leaves publishing to the owner.
metadata:
  version: "0.1.0"
---

# Theme change

Change the storefront without risking the live shop. Work on a copy, show the result, and hand the publish click to the owner.

## Before you start
1. Load the `house-rules` skill: rules plus platform notes. (Folder version: `house-rules.md` and `platforms/` at the kit root.)
2. Read `store/store-profile.md`. If it does not exist, run `store-setup` first.

## Steps

1. **Write the change in one line.** "Add a sale banner above the header from Nov 27 00:00 to Dec 1 23:59 (store time zone)."

2. **Make a safe copy.**
   - **Shopify:** duplicate the live theme. Name it "<theme> + <change> (<date>)". Shopify's theme library has a limit (20 themes), and every safe change adds a copy. When the library is within 3 of the limit, list the oldest unpublished copies and ask the owner which to delete. Deleting is Ask first; never delete the previous live theme.
   - **WooCommerce:** use the host's staging site, or a child theme for code changes. Never edit the live parent theme's files.
   - **Etsy:** there's no theme. Changes are the shop banner, announcement, sections and listing order. Draft them and get a yes before saving.

3. **Edit the copy only.**
   - Make the smallest change that does the job.
   - Prefer theme settings and sections over code edits.
   - For anything time-limited (sale banners, holiday notices), use a section with start and end timestamps that checks the time in the browser and on the server, so it hides itself. Never rely on someone to remove it.
   - After every file write, read the file back and compare it to what you meant to write.

4. **Check before handing over.**
   - Preview on mobile and desktop width (screenshot or preview link).
   - Confirm the checkout, cart and product pages still work.
   - Confirm nothing else changed: compare the files you didn't touch against the live theme.
   - For time-boxed sections, check the before, during and after behavior by testing with the timestamps.

5. **Hand over.**
   - Send the preview link and a one-line before/after.
   - Give the exact publish step ("Online Store → Themes → <copy name> → Publish").
   - Give a rollback note: the previous live theme stays in the library and can be republished in one click.

6. **After the owner publishes:** check the live page once and log it.

## Never
- Publish a theme, or edit the live theme directly, including through the theme editor. If a tool blocks a live-theme write, that's by design. Don't route around it.
- Add fake countdown timers, fake "people viewing" pop-ups or fake stock counters.
- Install theme apps or plugins without a yes.

## Output
Preview link, change summary, publish instructions, rollback note.
