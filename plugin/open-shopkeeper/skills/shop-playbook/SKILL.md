---
name: shop-playbook
description: >
  This skill should be used when the user asks "what can you do for my store", "how does Open
  Shopkeeper work", "show me the workflows", "give me prompts for my shop", "how do I run a sale
  end to end", or is unsure which shop skill or department fits a task. It maps the six departments,
  their agents, skills, prompts and end-to-end workflows.
metadata:
  version: "0.1.0"
---

# Shop playbook

Use this map to route any store task to the right department, skill and workflow.

## Departments

| Department | Agent | Skills | End-to-end workflow |
|---|---|---|---|
| I. Products & Sourcing | `sourcing-lead` | `product-scout`, `margin-check`, `listing-writer`, `backup-supplier` | Add a new product, from idea to live listing |
| II. Storefront & Promotions | `storefront-manager` | `sale-launcher`, `shopping-feed-check`, `site-copy`, `theme-change` | Run a sale, from plan to wrap-up |
| III. Content & Social | `content-lead` | `social-content`, `caption-writer`, `creator-outreach`, `creator-follow-up` | A week of free traffic |
| IV. Orders & Fulfillment | `fulfillment-lead` | `new-order-check`, `supplier-order-prep`, `tracking-update`, `gift-codes` | From order to delivered |
| V. Customer Desk | `customer-desk` | `inbox-triage`, `order-status-reply`, `return-refund-draft`, `review-reply` | Inbox zero, every day |
| VI. Running the Store | `store-manager` | `morning-brief`, `approvals-list`, `weekly-numbers`, `deadline-watch` | The owner's day and week |

Start-here skills: `store-setup` (first run), `house-rules` (load before any store action), and this playbook.

## Workflows and prompts
Each department has a step-by-step workflow and four ready-to-use prompts:
- plugin version: `references/<department>-workflow.md` and `references/<department>-prompts.md` in this skill
- folder version: `departments/<nn-department>/workflow.md` and `prompts.md`

Read the workflow before running a multi-step job, and follow its checkpoints.

## Routing tips
- Money question (price, discount, "can we afford"): `margin-check` first.
- Anything public (posts, review replies, site copy on live pages): draft, then `approvals-list`.
- "What's going on?" or "anything left?": `morning-brief`, or `approvals-list`.
- If no store profile exists yet: `store-setup`.
