---
name: caption-writer
description: >
  This skill should be used when the user asks to "write a caption", "write Pinterest
  descriptions", "add hashtags", "write alt text", "rewrite this post", or when social-content
  needs copy for Stories, Reels, TikToks, feed posts or pins. It writes platform-fit captions with
  the right disclosures and no prices.
metadata:
  version: "0.1.0"
---

# Caption writer

Write short captions that make people tap through, in the store's voice, honest by default.

## Before you start
1. Load the `house-rules` skill: rules plus platform notes. (Folder version: `house-rules.md` and `platforms/` at the kit root.)
2. Read `store/store-profile.md`. If it does not exist, run `store-setup` first.

## Rules for every caption
- **No prices.** Prices change; the product page is always current. During an approved sale, the percentage is fine ("20% off everything this weekend").
- Never mention a sale, or a deeper tier, before the owner approves it and it has started.
- **Disclosures:**
  - Gifted creator content: "received free" (and the platform's paid-partnership or branded-content label, when the creator uses one).
  - AI-generated people, voice or video: the platform's AI label.
- **No false claims:** no health claims, no "guaranteed delivery", no fake scarcity.
- Use the brand voice and the words to avoid from the profile.

## By platform

| Platform | Shape |
|---|---|
| Instagram / Facebook Reel or feed | A hook line under 125 characters, which shows before "more". Then 1–2 lines of value, then a call to action ("Link in bio"), then 3–5 specific hashtags. |
| Story | No caption field. Write the on-image text (6 words or fewer per line) and the sticker text. |
| TikTok | A hook plus a call to action in one or two lines, and 3–5 hashtags, including one broad and one niche. |
| Pinterest | A title (up to 100 characters) with the searchable phrase first ("Ceramic mug gift for coffee lovers"). A description of 2–3 natural sentences with keywords, and no hashtag lists. The destination link goes to the product or collection page. |
| Alt text | What's in the image, in one plain sentence, for screen readers. Not keywords. |

## Hashtags
Choose specific over huge: `#giftsforher` over `#love`. Use seasonal tags only in season. Don't use banned or unrelated trending tags.

## Output
For each item: caption (or title and description), hashtags, alt text, and any disclosure or label to switch on.
