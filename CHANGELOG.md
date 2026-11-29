# Changelog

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
