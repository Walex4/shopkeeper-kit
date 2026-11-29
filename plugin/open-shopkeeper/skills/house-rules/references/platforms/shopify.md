# Shopify notes

Skills read this file when `Platform: Shopify` is set in the store profile. Shopify changes its admin often, so if a menu isn't where this file says, search the admin and update this file.

## How to connect
- **Best:** a Shopify connector in Claude. It reads and writes through the Admin API: products, orders, discounts, themes, analytics.
- **Fallback:** the browser, signed in to the admin by the owner. Claude never types the password or 2FA code.
- If an API call is blocked for a protected action (publishing a theme, editing the live theme), don't work around it in the theme editor. Prepare the change and hand the final click to the owner.

## Where things live
| Need | Where |
|---|---|
| Orders, fulfillment status, risk analysis | Orders → order page (Fraud/Risk card) |
| Abandoned checkouts | Orders → Abandoned checkouts (`abandonedCheckouts` in the API) |
| Discounts | Discounts (automatic discounts and codes) |
| Theme and storefront | Online Store → Themes |
| Sessions, sales, conversion | Analytics → Reports (ShopifyQL through the API) |
| Google Shopping | the Google & YouTube app → Merchant Center |
| Customer email | Shopify Email, or the sending tool in the store profile |
| Chat inbox | Shopify Inbox |

## Discounts and sales
- **Automatic discounts** apply in the cart with no code. They suit site-wide sales and "taken off in your cart" messaging.
- **Codes** suit creators, gifts and win-backs. Gift codes for 100% off one product should be limited to one use, one customer and that product only.
- Usually only one product discount applies per cart line. Check how a new discount combines with existing ones before creating it (`combinesWith`).
- **Schedule, don't flip by hand.** Set `startsAt`/`endsAt` when you create the discount, then re-read it to confirm the status is SCHEDULED or ACTIVE.
- Automatic discounts usually sync to Google Merchant Center as promotions through the Google & YouTube app. Check that the promotion appears and is approved there (`shopping-feed-check`).

## Theme changes (safe path)
To find the live theme, query `themes(roles: [MAIN])`. A plain theme list is paged and may not show it.

1. Duplicate the live theme (`themeDuplicate`) and name the copy with the change and date.
2. Edit the copy only (`themeFilesUpsert` works on unpublished themes).
3. Check the copy with a preview link or screenshot.
4. The owner publishes the copy. Claude never publishes the theme.
5. For time-boxed banners, use a section with start/end timestamps. It shows and hides itself, and nobody has to remember to switch it off.

## Orders and fulfillment
- Dropshipping apps (DSers, AutoDS, Spocket, CJ and others) show the supplier order next to the Shopify order. Claude can prepare the supplier order, but the owner places and pays it.
- Watch for "incomplete address" errors. Some suppliers require a phone number.
- When tracking syncs back, Shopify emails the customer. Check that the order shows Fulfilled with a tracking link.

## Fees to record in the store profile
- Shopify Payments rate for the plan (% + fixed per online transaction).
- The third-party gateway fee if you don't use Shopify Payments.
- App fees that are charged per order.
- Look these up on the plan's pricing page. Don't guess.

## Policies to respect
- Shopify's Acceptable Use Policy.
- Google Merchant Center product data rules (accurate prices, availability, shipping).
- Platform rules on reviews: don't import reviews you can't verify.
