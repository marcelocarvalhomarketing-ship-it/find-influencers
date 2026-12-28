# find-influencers

A Claude Code skill that finds small Instagram creators to promote a product or service.

It asks seven questions, with examples, then collects public data from profiles (logged out) and builds a page with list and table views, search, sorting, filters, an invite score and alerts.

It never contacts anyone. Views, reach and shares are not measured.

## Install

Copy this folder to `~/.claude/skills/find-influencers`, then ask Claude to "find influencers".

## Files

- `SKILL.md`: the workflow
- `scripts/collect-profile.js`: reads a profile and its latest posts
- `scripts/collect-comments.js`: reads the comments of a post
- `scripts/make_page.py`: scores the data and builds the page

Needs Claude Code with a browser tool, and Python 3. Respect Instagram's terms and local privacy laws.
