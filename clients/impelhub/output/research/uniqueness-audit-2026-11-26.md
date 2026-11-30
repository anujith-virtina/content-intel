---
title: Uniqueness audit, competitor copied your feature
client: impelhub
date: 2026-11-26
topic: How a B2B founder should respond when a competitor copies their feature
audience: B2B founders, CEOs, growth leaders (SMB to mid-market)
stage: research
slug: competitor-copied-your-feature
---

# Uniqueness audit 2026-11-26

## Sources swept

- `clients/impelhub/output/research/_live-titles-2026-11-26.txt` (51 live posts, fresh today). The inventory file `published-posts-inventory.md` is stale (last_updated 2026-09-10); the live-titles file supersedes it for this run.
- `GET /wp-json/wp/v2/posts?per_page=100&status=publish` returned 52 published posts (page 2 returned HTTP 400, meaning no more pages, not a rate limit).
- `GET /wp-json/wp/v2/pages?per_page=100&status=publish` returned 83 pages. Matched on slug and fetched H2s, not the stored title.
- `GET /wp-json/wp/v2/search` for: "competitor copied", "competitor feature", "respond competitor", "competitive response", "copied feature", "new segment", "stop doing", "kill initiative".
- Body-level H2 fetch of every near match: posts 10891, 10365, 10383, 11382, 11419, 11715, 10677, 11813; pages 10237, 10943, 11577, 11173.

## Candidates

### Candidate 1: "What should we stop doing? How to kill a growth initiative that's already running"
- Check 1 title overlap: PASS
- Check 2 slug overlap: PASS (`what-to-stop-doing-growth-initiatives`, no 2+ word overlap)
- Check 3 keyword: PASS
- Check 4 angle: BORDERLINE. "Tell you what not to do" is the site's core thesis and is argued in 10677 (growth strategy scoring), 11955 (system not more strategy) and 11715 (sequencing).
- Check 5 cluster: FAIL. GTM / Growth Strategy cluster is saturated (11+ posts).
- Result: REJECTED (cluster saturation plus angle closeness).

### Candidate 2: "Should we enter a new segment or go deeper in the one we have?"
- Check 1: PASS. Check 2: PASS (`new-segment-or-go-deeper`). Check 3: PASS.
- Check 4: BORDERLINE. 12511 (ICP in 5 steps), 11189 (segmentation guide), 10570 (ICP grading) and 11287 all argue segment focus.
- Check 5: borderline-saturated ICP / customer cluster (8+ posts, plus 12511 since).
- Result: REJECTED (weaker angle separation).

### Candidate 3 (SELECTED): "A competitor copied your feature. Match it, ignore it, or reframe it?"
- Check 1 title overlap: PASS. No live title shares 3 consecutive content words. Nearest: "Why Sequencing Playbooks Beats Copying Frameworks" (shares only a "copy" stem).
- Check 2 slug overlap: PASS. `competitor-copied-your-feature` is not a substring of any post or page slug and shares at most 1 content word with any single slug (scripted check across 52 post + 83 page slugs).
- Check 3 primary keyword ("competitor copied your feature" / "how to respond to a competitor copying your product"): PASS. Not the focus of any slug or post.
- Check 4 angle: PASS. Every competitor post on the site is about ANALYSIS (how to find and score rivals: 10891, 10365, 10383, 11382, 11419) or the BattleBoard product page. None covers the RESPONSE DECISION after a specific competitor move. 11382 has one paragraph "From Competitor Moves to Countermoves" describing CounterEdge; this post cites it rather than repeats it. Post 12478's FAQ has one Q "What if a competitor just undercut us?" about price; this post's price section is about cutting price to defend against a copied feature and links 12478 rather than repeating its answer.
- Check 5 cluster: PASS. BattleBoard / Competitive cluster: 1 dedicated post (11382) plus 4 AI-competitor-analysis posts filed under AI/BI. Not saturated for a decision-response angle.
- Product fit: CounterEdge ("competitor adaptation strategy") and BattleBoard are exactly this use case (brand.md modules list).

**Final: Candidate 3, PASS on all 5 checks.**
