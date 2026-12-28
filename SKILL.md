---
name: find-influencers
description: Finds and analyzes small Instagram creators (influencers) to promote a product or service, and delivers a page with list and table views, filters, a score and alerts. Use when the user asks to find influencers, creators, partners or affiliates on Instagram, in any language (e.g. "quero encontrar influencers"), even without naming the skill. It never contacts anyone. For partnership strategy, fees and contracts, use an influencer marketing skill.
---

# Find influencers

Keep replies short, in the user's language. Never contact, follow, like or comment. Never present a guess as fact; what cannot be measured shows as "not measured".

## 1. Questions (one at a time, always with examples)

Skip what the request or the project already answers, showing the answer you assumed.

1. What are you going to sell, and for how much? E.g. a food photo app, $10 a month; a dough course, $60; house painting, quoted per job.
2. Who buys it? E.g. pizzeria owners; home bakers; homeowners planning a remodel.
3. Where? E.g. all of Brazil, in Portuguese; one city only; Florida, in English.
4. Which network and what size? E.g. Instagram, up to 50k followers; only 1k to 10k. (Automatic analysis works on Instagram only; say so if they pick another.)
5. What do you offer the creator? E.g. free product for an honest video; 30% per sale; $40 per video.
6. Who is out? E.g. anyone selling something similar; photography teachers; inactive accounts; politics.
7. How many names and how active? E.g. 50 names that posted in the last 7 days; 20 names, last 30 days.

Then summarize in up to 7 lines, give a time estimate (collecting and analyzing 50 profiles took about 20 minutes, plus finding the names) and wait for approval.

## 2. Find the names

Search the web for the buyer profile (people who teach, advise or sell to them), with several terms and places. Open each handle to confirm it: follower limit and exclusion list. Bring 20% extra, since many are inactive. Paid tools only with approval and the cost stated first.

## 3. Collect (in-app browser, logged out)

If a login wall, block or captcha shows up, stop and say so; do not work around it.

1. On an instagram.com tab, read `scripts/collect-profile.js` and store it once with javascript_tool: `localStorage.fn_code = <file contents as a string>`.
2. For each profile: `navigate`, then `await eval(localStorage.fn_code)`. Use browser_batch with up to 15 profiles.
3. Comments: open the 2 recent own posts (up to 120 days) with the most comments and run `scripts/collect-comments.js` the same way (`localStorage.fn_com`), at the post's own address.
4. Views, reach and shares do not show: "not measured".

The scripts read Instagram pages in English or Portuguese.

## 4. Judge and build the data

- Own post: from the profile or the same person or business. Collabs with third parties do not count.
- Pinned posts: drop the first 3 when they are older than the ones that follow.
- `lk` and `cm`: median of the latest own posts, up to 9. Hidden likes (the post description has no like count) are left out and become an alert.
- `fp`/`tot`: how many commenters seem to be the buyer from question 2, judged by name and text. Do not count the profile owner. It is a guess; say so.
- `buy`: 20 they ask about a third-party product; 15 they ask for price, brand or link; 10 they praise the creator's own course or service; 5 little; 0 nothing.
- `alerts`: competes with the product, neighboring service, anything the user asked to avoid. The page adds inactivity, low reaction and small sample alerts by itself.

Save `data.json` in the project folder:

```json
{"title":"Find influencers","date":"2026-12-28","max_days":7,"audience":"food business owners",
 "profiles":[{"h":"handle","desc":"what they are","f":4240,"fp":4,"tot":6,"buy":15,"lk":39,"cm":3,"last_post":"2026-12-26","posts14":3,"alerts":[]}]}
```

`posts14` = own posts in the last 14 days. `type` is optional: use it only when the creators split into 2 or more groups that help the choice. Without it the filter is hidden.

Leave `brand` out: the page uses the skill's own identity (near-black blue #0E1730 with white text, sand #F7F4EF, charcoal #22201E, Manrope and Inter, a person symbol). Use a project brand only if the user asks: `"brand":{"accent","ink","paper","title_font","font","symbol_svg"}`.

The audience column is always called "Commenters in your audience".

## 5. Deliver

1. `python3 ~/.claude/skills/find-influencers/scripts/make_page.py data.json influencers.html`
2. Check it on desktop and phone.
3. Publish it as a private artifact. Give the link, the 10 best with each alert, how many were left out and why, and the time spent.

Score (0 to 100): commenter is a buyer (35; 30% or more is full), buying signal (20), engagement (15; 2% is full), posting frequency (15), divided by 85.
