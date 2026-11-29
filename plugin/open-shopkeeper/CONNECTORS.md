# Connectors

## How tool references work

Skills in this kit name tools by category rather than by product, using a `~~` prefix: `~~store platform`, `~~email sender` and so on. Whatever tool the store connects in that category fills the slot. Record which tool fills each slot in `store/store-profile.md` under "Connected tools".

If no connector exists for a category, Claude can usually do the step in the browser, with the owner signed in, or prepare it for the owner to finish. The house rules apply either way.

## Categories

| Category | Placeholder | Common options | Used by |
|---|---|---|---|
| Store platform | `~~store platform` | Shopify, Etsy, WooCommerce | every department |
| Supplier app | `~~supplier app` | DSers, AutoDS, Spocket, CJ, AliDropship, Printful, Printify | Products & Sourcing, Orders & Fulfillment |
| Email sender | `~~email sender` | Shopify Email, Klaviyo, Mailchimp, Resend, Omnisend | Storefront & Promotions, Customer Desk |
| Inbox | `~~inbox` | Gmail, Outlook, Shopify Inbox, Etsy Messages, Gorgias, Help Scout | Customer Desk |
| Social scheduler | `~~social scheduler` | Meta Business Suite, Pinterest, Later, Buffer, TikTok Studio | Content & Social |
| Shopping feed | `~~shopping feed` | Google Merchant Center (via the platform's Google app) | Storefront & Promotions |
| Reviews app | `~~reviews app` | Judge.me, Yotpo, Loox, Etsy reviews, WooCommerce reviews | Customer Desk |
| Files and notes | `~~files` | the store's working folder, Google Drive, Notion | Running the Store |

## What Claude never does with connectors

- Create API keys or app credentials, or paste them anywhere. The owner connects every tool.
- Approve permission prompts or OAuth grants for the owner.
- Use a connector to do anything in the "Never" tier of the house rules.
