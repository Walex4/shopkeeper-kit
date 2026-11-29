# Contributing

Thanks for helping make store work easier for small sellers.

## Good contributions
- Fixes to platform notes when Shopify, Etsy or WooCommerce change their admin or rules. Include the date you checked.
- New platform notes (BigCommerce, Squarespace, Wix, TikTok Shop) that follow the shape of the files in `platforms/`.
- Sharper skills: clearer steps, better checks, fewer wasted tool calls.
- Bug fixes to `scripts/` and the margin calculator, with a test.

## Rules for every change
- Keep the house rules intact. A pull request that weakens a "Never" rule or removes an approval step won't be merged.
- No real store data, customer names, supplier costs, keys or screenshots of admin pages in the repo.
- Skills are instructions for Claude: imperative, specific and short. Detailed material goes in a `references/` folder next to the SKILL.md.
- Edit the department folders, never `plugin/` (it's generated). Run `python3 scripts/build_plugin.py` and commit the rebuilt `plugin/` with your change.
- If you change a `prompts.md`, run `python3 scripts/build_site.py` so the website's prompts library matches.
- Run the margin tests: `python3 departments/01-products-sourcing/skills/margin-check/scripts/test_margin.py`.
- The same checks run automatically on every pull request. A pull request that changes the source without rebuilding `plugin/` fails the check.
- Report safety problems privately; see `SECURITY.md`.

## Folder conventions
- Each department folder has `agent.md`, `skills/`, `prompts.md` and `workflow.md`.
- Skill folder names are unique across the whole kit and use kebab-case, because they become plugin skill names.
