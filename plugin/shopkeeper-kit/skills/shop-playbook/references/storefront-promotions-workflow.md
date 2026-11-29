# Workflow: run a sale, from plan to wrap-up

**Department:** Storefront & Promotions. **Agent:** `storefront-manager`. **Typical time:** plan in one session, at least 3 days before the start. Wrap-up the day after it ends.

```
margin-check → sale-launcher (plan) → [owner yes] → schedule discount → theme-change (banner) → shopping-feed-check → hand off to Content → watch → wrap-up
```

| Step | Skill | What happens | Done when |
|---|---|---|---|
| 1. Safe depth | `margin-check` | Run every candidate product with `--discount`, and read `max_discount_pct` | A depth is chosen that clears the floor for all included products |
| 2. Plan | `sale-launcher` | Set dates and times (the store's time zone), products, depth, any later tier (for example, deeper on the last two days), banner text and email plan | A one-page plan is ready |
| 3. Approve | owner | One message: depth, dates, products, profit per order, what turns on and off by itself | A clear yes |
| 4. Schedule | `sale-launcher` | Create the discount or sale with start and end times. Re-read it to confirm SCHEDULED. | The status is verified |
| 5. Banner | `theme-change` | Add a time-boxed banner or section on a theme copy. The owner publishes the copy. | The preview shows the banner only within the sale window |
| 6. Feed | `shopping-feed-check` | Confirm the promotion appears in Merchant Center, or create it there, and that it's approved | Approved, or the reason is known |
| 7. Announce | hand off | Content & Social schedules posts. Captions use the percentage, not prices. | Posts are scheduled |
| 8. Watch | `morning-brief` | Each morning: the sale is active, banner visible, orders, any customer questions | Brief sent |
| 9. Wrap-up | `sale-launcher` | Confirm the discount ended by itself and the banner is hidden. Revert any sale prices. Write a recap. | The recap is in the action log |

## Checkpoints
- Never announce a later, deeper tier before it starts, or before the owner approves it.
- If the theme copy isn't published 24 hours before the start, warn the owner in the morning brief. The discount still works without the banner.
- Etsy: check Etsy's current rules on price changes before a sale before planning step 4.
