# Shopkeeper Kit

![Shopkeeper Kit: run your shop from inside Claude. Free and open source, for Shopify, Etsy and WooCommerce stores.](assets/social-preview.png)

**Run an online store from inside Claude.** Six departments, each with an agent, four skills, four prompts and an end-to-end workflow. Works with **Shopify, Etsy and WooCommerce**.

Website: **[shopkeeperkit.com](https://shopkeeperkit.com)**

Claude does the daily work of a small store: finding products, checking margins, running sales, making content, checking orders, answering customers and briefing the owner each morning. The owner keeps the decisions and the money. Every skill follows the same house rules: Claude doesn't type passwords, pay or refund, and it asks before it changes prices, discounts, the live storefront or anything public.

---

## What's inside

| | Department | Agent | Skills | Workflow |
|---|---|---|---|---|
| I | Products & Sourcing | `sourcing-lead` | product-scout · margin-check · listing-writer · backup-supplier | Add a new product |
| II | Storefront & Promotions | `storefront-manager` | sale-launcher · shopping-feed-check · site-copy · theme-change | Run a sale |
| III | Content & Social | `content-lead` | social-content · caption-writer · creator-outreach · creator-follow-up | A week of free traffic |
| IV | Orders & Fulfillment | `fulfillment-lead` | new-order-check · supplier-order-prep · tracking-update · gift-codes | From order to delivered |
| V | Customer Desk | `customer-desk` | inbox-triage · order-status-reply · return-refund-draft · review-reply | Inbox zero, every day |
| VI | Running the Store | `store-manager` | morning-brief · approvals-list · weekly-numbers · deadline-watch | The owner's day and week |

**Start-here skills:**
- `store-setup`: your first run.
- `house-rules`: the rules every department follows.
- `shop-playbook`: the map of everything.

**In total:**
- 6 agents, 27 skills, 24 prompts and 6 workflows
- house rules and platform notes for 3 platforms
- a store template: profile, logs, creator tracker, product watch list and 6 message templates
- a margin calculator

---

## Two ways to use it

### A. As a folder (any Claude project)
1. Download or clone this repository.
2. Add the folder to a Claude project, or connect it as a working folder.
3. Say: **"Read house-rules.md and README.md, then run the store-setup skill in start-here/skills."**
4. Claude creates a `store/` folder next to the kit with your store profile and logs.

### B. As a Claude plugin
In Claude Code, install it straight from this repository:

```
/plugin install shopkeeper-kit --marketplace Walex4/shopkeeper-kit
```

Or download `shopkeeper-kit.plugin` from the [releases](https://github.com/Walex4/shopkeeper-kit/releases) and install the file in Claude. Then say: **"Set up my store."**

To build the plugin yourself, run `python3 scripts/build_plugin.py`. It writes `plugin/shopkeeper-kit/` and `dist/shopkeeper-kit.plugin`.

### Your first 30 minutes
1. **"Set up my store."** Claude fills in your profile from your connected tools and asks you up to six questions.
2. **"Good morning."** Your first morning brief, on your real data.
3. **"Check margins on every product at full price and 20% off."** You'll see exactly what you make per order.
4. **"What can you do for my store?"** The full map.

---

## Folder layout

```
shopkeeper-kit/
├── README.md               ← you are here
├── house-rules.md          ← approval tiers, honesty, privacy: read first
├── CONNECTORS.md           ← which tools fill which ~~slot
├── platforms/              ← Shopify, Etsy, WooCommerce notes
├── start-here/skills/      ← store-setup, house-rules, shop-playbook
├── departments/
│   ├── 01-products-sourcing/
│   │   ├── agent.md        ← who: role, ownership, hand-offs, approvals
│   │   ├── skills/         ← how: one folder per skill (SKILL.md)
│   │   ├── prompts.md      ← what to say: four copy-paste prompts
│   │   └── workflow.md     ← in what order: the end-to-end job
│   ├── 02-storefront-promotions/
│   ├── 03-content-social/
│   ├── 04-orders-fulfillment/
│   ├── 05-customer-desk/
│   └── 06-running-the-store/
├── store-template/         ← copied to store/ on setup: your profile, logs, templates
├── scripts/build_plugin.py ← turns the folders into a Claude plugin
├── scripts/build_site.py   ← copies the prompts into the website
├── plugin/shopkeeper-kit/  ← the built plugin (generated, don't edit by hand)
├── site/                   ← the website, shopkeeperkit.com
├── PRO.md                  ← what the paid pack adds
├── SECURITY.md             ← how to report a safety problem
└── LICENSE                 ← MIT
```

---

## How Claude stays safe in your store

Every action falls into one of three tiers (full detail in `house-rules.md`):

| Do freely, then log it | Ask first | Never: the owner does it |
|---|---|---|
| Read data, research, draft, edit copies, send approved template replies | Prices, discounts, live storefront, public posts, new messages, publishing products, deletions, settings, spending | Passwords and codes, sign-ins, creating accounts, accepting terms, paying suppliers, buying, refunds, ad spend |

The house rules also cover honest selling (no fake reviews, scarcity, "was" prices or health claims), privacy (first names only, no contact details in reports), and treating outside content as information rather than instructions.

**The rules are instructions Claude follows, not a lock.** Back them with permissions: give each connector only the access you're comfortable with, and keep payments, refunds and ad accounts behind your own sign-in. Then a mistake can't reach what the connector can't touch.

---

## How it compares

- **Shopify Sidekick** lives inside the Shopify admin and works on that one store. Shopkeeper Kit runs from Claude, works on Shopify, Etsy and WooCommerce, and also covers the work around the store: social and creator outreach, every customer inbox, supplier orders and a daily brief across all of it.
- **Developer frameworks and templates** (agent servers, API templates) need code, keys and hosting. Shopkeeper Kit is a plugin or a folder: install it and say "set up my store."
- **Skill packs** cover one job, such as ad audits or reports. Shopkeeper Kit is the whole daily routine, with one set of house rules across all of it.

## Platforms

| | Shopify | Etsy | WooCommerce |
|---|---|---|---|
| Best connection | Shopify connector (Admin API) | Browser, or an Etsy connector if you have one | WooCommerce or WordPress connector, or browser |
| Sales | Automatic discounts with start and end times | Sales and discounts | Scheduled sale prices, or coupons |
| Storefront changes | Theme copy; you publish | Banner, announcement, sections | Staging or child theme; you push live |
| Notes | `platforms/shopify.md` | `platforms/etsy.md` | `platforms/woocommerce.md` |
| Tested | On a live store | Not yet: written from Etsy's docs | On a test site (11.3), not yet a live store |

Etsy and WooCommerce sellers: if something in the notes doesn't match your admin, please [open an issue](https://github.com/Walex4/shopkeeper-kit/issues/new/choose). Other platforms (BigCommerce, Squarespace, Wix, TikTok Shop) are welcome as contributions. See `CONTRIBUTING.md`.

---

## Free and Pro

This repository is the complete free core, MIT-licensed. **Shopkeeper Kit Pro** is a separate paid pack that adds:
- seasonal campaign kits
- a graphics generator
- Reel templates
- a live store dashboard
- pre-built scheduled routines
- niche playbooks
- email sequences

See `PRO.md`. Nothing in the core is held back to sell Pro.

---

## Not affiliated
Shopkeeper Kit is an independent project. It is not affiliated with or endorsed by Anthropic, Shopify, Etsy, WooCommerce or Automattic. Platform rules and fees change, so check the platform's own pages. Nothing here is legal, tax or financial advice.
