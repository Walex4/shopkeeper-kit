# Changelog

## Unreleased
- House rules: "Review before done", a required check before any task is called done or anything is sent, posted or published: see it as a customer does, one number everywhere, links agree with the message, plan the next switch, hold work behind a blocked step, and report what was checked. From a live store, where a sale switch left one page showing the old discount.

## 0.3.1
- House rules, README and plugin README say plainly that the rules are instructions Claude follows, and advise backing them with least-access connector permissions.
- README: "How it compares" (Shopify Sidekick, developer frameworks, skill packs).

## 0.3.0 (ready for launch)
- **WooCommerce, checked on a test site (WooCommerce 11.3):**
  - `sale-launcher` no longer tells Claude to schedule sales with bulk edit. Bulk edit has no dates, so a sale set that way never ends by itself. Dated sales now go on each product (and each variation), with a reminder if bulk edit is used.
  - `gift-codes` limits a free-product coupon to 1 item, so a gifted code can't make several units free.
  - Platform notes: Analytics and Payments are their own menus, coupons have no start date, scheduled sale dates are whole days, and what each order status means.
- **Shopify, from a live store:** what to do when the API can't edit store policies, the rich-text editor's Save button, and keeping one fact consistent across pages, posts and banners.
- `site-copy` has a "when a fact changes everywhere" sweep, and `deadline-watch` hands date changes to it.
- Each platform note and the README say how that platform was tested. Etsy is written from Etsy's docs and still needs a live-shop tester.
- New: issue forms, a pull request checklist that protects the house rules, `SECURITY.md`, and an automatic check on every pull request.
- The website now lives in `site/`, with a preview image for link cards.

## 0.2.1
- Finished the rename in skill and agent descriptions.

## 0.2.0 (new name)
- Open Shopkeeper is now **Shopkeeper Kit**. The repository moved to `Walex4/shopkeeper-kit` (old links redirect) and the plugin is now `shopkeeper-kit`.
- If you installed `open-shopkeeper`, install `shopkeeper-kit` and remove the old one. Your `store/` folder works as it is.
- New website: https://shopkeeperkit.com

## 0.1.1 (after the first live-store test)
- `margin-check` judges each product by its worst variant, and says where unit costs live.
- `store-setup` fetches only the refund and shipping policies, and handles stores whose only orders are $0 test or gift orders.
- The store template now includes `approvals.md`. `products-watch.csv` has clearer profit columns.
- `gift-codes` and `new-order-check` read use counts, because a used-up code can still show "Active".
- `morning-brief` names any channel it couldn't check, works at any time of day, and skips supplier orders that are already paid.
- `theme-change` watches Shopify's theme library limit. `sale-launcher` checks what's actually in a sale collection.

## 0.1.0 (first release)
- Six departments, each with an agent, four skills, four prompts and a workflow.
- Start-here skills: `store-setup` and `house-rules`.
- Platform notes for Shopify, Etsy and WooCommerce.
- Store template: profile, logs, creator tracker, product watch list, message templates.
- `margin.py`, a margin and discount calculator used by `margin-check` and `sale-launcher`.
- A build script that packages the departments as a Claude plugin.
