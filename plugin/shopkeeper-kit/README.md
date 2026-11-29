# Shopkeeper Kit (plugin)

Run an online store from inside Claude: six departments (products, storefront, content, orders, customer desk, running the store) with agents, skills, prompts and workflows for Shopify, Etsy and WooCommerce.

## Install
In Claude Code:

    /plugin install shopkeeper-kit --marketplace Walex4/shopkeeper-kit

Or download `shopkeeper-kit.plugin` from the repository's releases and install the file in Claude.

## Start
Say **"set up my store"**. The `store-setup` skill creates a `store/` folder in your working folder and fills in your store profile from your connected tools.

Then try **"good morning"** for your first morning brief, or **"what can you do for my store"** for the full map.

## What's inside
- 6 agents, one per department
- 27 skills: approvals-list, backup-supplier, caption-writer, creator-follow-up, creator-outreach, deadline-watch, gift-codes, house-rules, inbox-triage, listing-writer, margin-check, morning-brief, new-order-check, order-status-reply, product-scout, return-refund-draft, review-reply, sale-launcher, shop-playbook, shopping-feed-check, site-copy, social-content, store-setup, supplier-order-prep, theme-change, tracking-update, weekly-numbers
- Workflows and prompts in `skills/shop-playbook/references/`
- House rules and platform notes in `skills/house-rules/references/`

Every skill follows the house rules: Claude doesn't type passwords or codes, pay or refund, and it asks before changing prices, discounts, the live storefront or anything public. The rules are instructions, so also give each connector only the access you're comfortable with.

License: MIT. Version 0.3.1.
