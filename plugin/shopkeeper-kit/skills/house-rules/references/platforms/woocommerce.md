# WooCommerce notes

Skills read this file when `Platform: WooCommerce` is set in the store profile. WooCommerce runs on the owner's own WordPress site, so the plugins and host vary from store to store. Record yours in the store profile under "Connected tools".

## How to connect
- **Best:** a WooCommerce or WordPress connector, or a tool built on the WooCommerce REST API. The owner creates the API keys in WooCommerce → Settings → Advanced → REST API and connects the tool. Claude never sees or pastes the keys.
- **Fallback:** the browser, signed in to wp-admin by the owner. Claude never types the password or 2FA code.

## Where things live
| Need | Where |
|---|---|
| Orders | WooCommerce → Orders |
| Products, sale prices | Products → edit product → General tab |
| Coupons | Marketing → Coupons |
| Reports and analytics | WooCommerce → Analytics |
| Theme and storefront | Appearance → Themes / Editor (use staging) |
| Google Shopping | Google for WooCommerce extension (or the feed plugin in use) |
| Customer email | WooCommerce → Settings → Emails, or the email tool in the store profile |
| Reviews | Products → Reviews |

## Discounts and sales
- **Scheduled sale price:** on each product, set "Sale price" with start and end dates. This shows a sale price with no code. Use it for site-wide "taken off" sales on a set of products.
- **Coupons:** codes with usage limits, product limits and expiry dates. Use them for creators, gifts and win-backs.
- **Automatic cart discounts** (with no code) need an extension. Check which one is installed before promising "no code needed".
- Changing many sale prices is a bulk price change. Log every product in `price-change-log.csv` and get the owner's yes first.

## Storefront changes (safe path)
1. Use the host's staging site, or a duplicate page or template.
2. Make and check the change there.
3. The owner pushes staging to live, or publishes the page.
4. Never edit the live theme's files directly. Use a child theme for code changes.

## Orders and fulfillment
- Order statuses: Pending payment → Processing (paid, ready to fulfill) → Completed (shipped). On hold means the payment needs checking.
- Dropshipping plugins (AliDropship, Spocket, CJ and others) prepare supplier orders. The owner places and pays them.
- Tracking: confirm that the tracking plugin adds the number to the customer's "Completed" email.

## Fees to record in the store profile
- Payment gateway rate (WooPayments, Stripe, PayPal: % + fixed).
- Hosting and plugin subscriptions are monthly overhead, not per-order costs. Don't include them in the per-order margin. Show them in `weekly-numbers` instead.
- Look up gateway rates on the provider's pricing page. Don't guess.

## Security
- Keep WordPress, WooCommerce and plugins updated. That's the owner's or host's job. Flag outdated plugins in the morning brief if the dashboard shows them.
- Never install plugins without the owner's yes.
