# WooCommerce notes

Skills read this file when `Platform: WooCommerce` is set in the store profile. WooCommerce runs on the owner's own WordPress site, so the plugins and host vary from store to store. Record yours in the store profile under "Connected tools".

> **Testing status:** checked against a WooCommerce 11.3 test site (WordPress Playground) in November 2026: menus, sale prices and their schedule, bulk edit, coupons and order statuses. Not yet run on a live store with real orders. If something doesn't match your admin, please open an issue.

## How to connect
- **Best:** a WooCommerce or WordPress connector, or a tool built on the WooCommerce REST API. The owner creates the API keys in WooCommerce → Settings → Advanced → REST API keys and connects the tool. Claude never sees or pastes the keys.
- **Fallback:** the browser, signed in to wp-admin by the owner. Claude never types the password or 2FA code.

## Where things live
| Need | Where |
|---|---|
| Orders | WooCommerce → Orders |
| Products, sale prices | Products → edit product → General tab (variable products: Variations tab, per variation) |
| Coupons | Marketing → Coupons (also WooCommerce → Coupons) |
| Reports and analytics | Analytics (its own menu: Revenue, Orders, Products, Coupons, Stock) |
| Payment gateways | Payments (its own menu), or WooCommerce → Settings → Payments |
| Theme and storefront | Appearance → Themes / Editor (use staging) |
| Google Shopping | Google for WooCommerce extension (or the feed plugin in use) |
| Customer email | WooCommerce → Settings → Emails, or the email tool in the store profile |
| Reviews | Products → Reviews |

## Discounts and sales
- **Scheduled sale price:** on each product, set "Sale price", click "Schedule" and pick the start and end dates. Variable products need this on each variation. Shoppers see the sale price with no code.
  - Dates are whole days in the site's time zone: the sale starts at the beginning of the start date and ends at the end of the end date. You can't pick an hour.
  - WordPress switches sale prices with its scheduled tasks, so on a quiet site the switch can run late. Check the storefront price on the first and last day.
- **Bulk edit has no dates.** Products → select → Bulk edit can set sale prices on many products at once ("Set to regular price decreased by %"), but the sale starts straight away and never ends by itself. Use it only with a reminder to remove the sale prices at the end, and log every product.
- **Coupons:** codes with usage limits, product limits and an expiry date, but no start date. Use them for creators, gifts and win-backs. For a dated sale with a code, create the coupon when the sale starts.
- **Automatic cart discounts** (with no code) need an extension. Check which one is installed before promising "no code needed".
- Changing many sale prices is a bulk price change. Log every product in `price-change-log.csv` and get the owner's yes first.

## Storefront changes (safe path)
1. Use the host's staging site, or a duplicate page or template.
2. Make and check the change there.
3. The owner pushes staging to live, or publishes the page.
4. Never edit the live theme's files directly. Use a child theme for code changes.

## Orders and fulfillment
- Order statuses: Pending payment (not paid yet) → Processing (paid, ready to fulfill) → Completed (shipped). On hold means the store is waiting to confirm a payment, such as a bank transfer: stock is reserved, but don't fulfill until it's paid. The others are Cancelled, Refunded, Failed and Draft.
- Dropshipping plugins (AliDropship, Spocket, CJ and others) prepare supplier orders. The owner places and pays them.
- Tracking: confirm that the tracking plugin adds the number to the customer's "Completed" email.

## Fees to record in the store profile
- Payment gateway rate (WooPayments, Stripe, PayPal: % + fixed).
- Hosting and plugin subscriptions are monthly overhead, not per-order costs. Don't include them in the per-order margin. Show them in `weekly-numbers` instead.
- Look up gateway rates on the provider's pricing page. Don't guess.

## Security
- Keep WordPress, WooCommerce and plugins updated. That's the owner's or host's job. Flag outdated plugins in the morning brief if the dashboard shows them.
- Never install plugins without the owner's yes.
