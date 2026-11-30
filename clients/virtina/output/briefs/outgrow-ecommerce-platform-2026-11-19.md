---
title: "Shopify Plus vs BigCommerce Enterprise vs Custom WooCommerce: What to Choose When You Outgrow Your Platform"
client: virtina
date: 2026-11-19
topic: Choosing a next platform (Shopify Plus, BigCommerce top tier, custom WooCommerce) by the limit you hit
audience: Owners and ops leads of growing B2B and B2C stores, about $1M-$50M GMV, on Shopify standard, BigCommerce standard, hosted WooCommerce, Wix or Volusion
stage: brief
slug: outgrow-ecommerce-platform (see section 0 for a Check 2 flag and a fallback)
author: Gigi JK
---

# Brief: outgrow-ecommerce-platform

Research (the only fact source): `clients/virtina/output/research/outgrow-platform-plus-bc-woo-2026-11-19.md`. Fact numbers below ("F7") refer to its section 2.

## 0. Flags for the orchestrator (read first)

1. **Slug Check 2 technical FAIL.** `outgrow-ecommerce-platform` shares two words ("ecommerce", "platform") with the live page slug `ecommerce-platform-migration`. Rule 1 Check 2 rejects 2+ word overlap, and pages count (Pre-check 0). It also shares "ecommerce" with `ecommerce-replatform` and `ecommerce-platforms-comparison`. The title is locked, the slug is not. **Fallback slug: `outgrow-platform-which-limit`** (only "platform" overlaps, 1 word). Orchestrator decides. If the user insists on the given slug, record it as a user override in the audit file.
2. **Neighbour H2s NOT read for 3 pages.** WebFetch and Bash are not available to me in this run. I could not list the H2s of `/ecommerce-platforms-comparison/` (29137, 2022 four-platform guide), `/ecommerce-platform-migration/`, `/why-businesses-are-leaving-shopify/` (H2s are Format B questions about leaving Shopify per the inventory excerpt) or `/ecommerce-replatform/` (a service page). The research file already read 43907, 43728, 44098, 27145, shopify-plus-features and bigcommerce-enterprise-features, and I used those. **The creator or publisher must fetch the four unread pages and grep their H2/H3 against the H2s below before the build.** My H2s are worded to avoid the known neighbour phrasing, and the angle (limit-first, three top-tier paths) is not the angle of any of the four by title and inventory excerpt. Treat Check 4 as PASS on known evidence, PENDING on those four.
3. **External links conflict.** The user asked for the Shopify Plus plan help page and BigCommerce Platform Limits as the 2 externals. MUST-FOLLOW section 6 and the section 9 checklist say never link competitor domains (shopify.com, bigcommerce.com) and require a clean count. The rule file wins. **Plan: externals are woocommerce.com/pricing/ and developer.woocommerce.com HPOS docs (both Woo-owned, both in the fact bank). Shopify and BigCommerce facts are cited in plain text, naming the source page and "checked November 2026".** If the user wants the two platform links, they must approve an exception explicitly.
4. **Internal links "not in conclusion" rule.** Section 6 says internal links in body sections only. The user wants the second Shopify and BigCommerce links near the end. Plan: the second links sit in the last body H2 ("How do you make the call in five steps?"), which is a body section, not the Conclusion block. Conclusion stays link-free. The FAQ stays link-free.
5. **BigCommerce naming resolved, with a confirm step.** A search summary of BigCommerce's own page (`bigcommerce.com/dm/plan-pricing-updates-2026`) states plans were renamed effective June 1, 2026 and that Enterprise is now called Performance (Standard = Core, Plus = Growth, Pro = Scale). I did not open the page. The research file also found "Performance" in the docs. Treatment: title keeps "BigCommerce Enterprise" (searched name). In the first mention, write: BigCommerce renamed its Enterprise plan to Performance in June 2026, so this article uses "BigCommerce Enterprise" for that top contracted tier and says "Performance" where a limits table does. **Creator/publisher must open the BigCommerce page once to confirm the rename before publish.** Do not quote any price or "from $X" for it (still on the DO NOT CLAIM list; third-party pages float "$1,499" but no BigCommerce page was opened).
6. **Category id for BigCommerce not found** in any local file. I could not query WP. Use 79, 99, 338, 415 (see section 8). The publisher should query `GET /wp-json/wp/v2/categories?search=bigcommerce` and add it if it exists.
7. **Competitor-analysis file (rule 4c) still missing** (research section 9 says so). Must exist before publish.

## 1. Format choice (MUST-FOLLOW section 11)

1. **Chosen: Format D, decision-tree / playbook.** Standard frame (H1, featured image, Summary, Introduction, TOC, body, PAA, Conclusion, FAQ, bio). Body H2s are sequenced decisions: pick the answer, find your limit, compare, price the shape, weigh control, price the migration, check the team, test "do nothing", then decide in five steps.
2. **Reason (one sentence):** "Which platform do I move to?" is a build-vs-buy and platform-selection decision, which is exactly Format D's job, and the user's AI-visibility ask is met by question H2s inside it.
3. **Recency check (last 10 published, from briefs and inventory; inventory itself is stale to 2026-09-09):** 44119 A, 44098 unconfirmed, 43921 A, 43907 C, 43876 A, 43863 B, 43857 C, 43845 B, 43805 D, 43893 D (preview draft for an old post, not a live new post).
4. **Overused and skipped:** Format A (3 of 10: 44119, 43921, 43876, at the ceiling). Format C (2, plus 43758 just outside; a fair three-way comparison is not a ranked opinion list). B (2) skipped: the user's outline is limit-first, not reader Q&A. E skipped (not contrarian). F skipped (no client result may be named).
5. **Caveat:** Format D is at 1 to 2 of 10 (43805, possibly 44098; 43893 is a refresh draft and I do not count it). If the publisher confirms 44098 is D AND counts 43893, D reaches 3 and the rule says switch to A. In that case keep this outline unchanged; only the label changes.
6. **Format D obligations for the creator:** every section ends with a one-sentence decision rule ("If X, then Y"). Section 9 is a numbered decision sequence. Never end a section with "it depends".

## 2. Uniqueness verdict

Method: inventory (stale, posts only), the research file's live reads, the 2026-11 briefs, and the user's live-search list. Not run by me: the /pages and /search REST sweep (no tool). Publisher must run it.

| Neighbour | What it owns | Our overlap | Verdict |
|---|---|---|---|
| /shopify-or-bigcommerce-for-wholesale/ (43907) | Quotes, price lists, company accounts, net terms, ERP, B2B decision | B2B ceiling only | One short H3, then link. No quote or price-list depth. |
| /woocommerce-vs-bigcommerce/ (43728) | Woo vs BC cost, transaction fees, SEO, switching | Cost shape of two paths | Shape only, link to 43728 for fee detail. No H2 on SEO, speed or "can you switch later". |
| /wix-vs-shopify-vs-woocommerce/ (44098) | Leaving Wix, signs you outgrew Wix, 12-month cost | "Outgrown" framing | Different starting point (already on a mainstream or hosted platform, moving to a top tier). No "signs you have outgrown" H2, no "12 months" cost H2. |
| /shopify-vs-shopify-plus/ (27145, 2022) | Plan fundamentals, Shopify vs Plus | Plus info | We never explain what Shopify is. We cite Plus limits only. |
| /shopify-plus-features/ and /bigcommerce-enterprise-features/ | Feature tours of one platform each | Plus and BC top tier | We never tour features. Only ceilings and what removes them. |
| /ecommerce-platforms-comparison/ (29137) | 2022 four-platform comparison incl. Magento | Three-way compare | No Magento. Limit-first, numbers dated Nov 2026. H2s PENDING fetch. |
| /why-businesses-are-leaving-shopify/ (42441) | Renting vs owning, deplatforming risk | "Ownership" | We treat ownership as one row of control, not the thesis. H2s PENDING fetch. |
| /ecommerce-platform-migration/, /ecommerce-replatform/ | Migration or replatform service content | Migration section | One H2 on risk, links to /ecommerce-replatform/. H2s PENDING fetch. |
| /best-platform-for-healthcare-ecommerce/ (40424) | Healthcare three-way pick | Same three platforms | Vertical-specific vs ours limit-specific. No healthcare content. |

Checks: **C1 PASS** (max 2 consecutive content-word match: "Shopify Plus", "BigCommerce Enterprise"). **C2 FLAG** (section 0.1). **C3 PASS** (the exact phrase pair "Shopify Plus vs BigCommerce Enterprise" is not a focus keyword; shopify-plus-features and bigcommerce-enterprise-features each own only their single-platform term). **C4 PASS on known evidence, PENDING on four unread pages.** **C5: cluster saturated (6+), sub-niche justified** by the limit-first angle, which no live post owns (rule 4c saturation note).
Phrasing guard: none of the neighbour sentences were readable verbatim here. Run the 8-gram check before push.

## 3. Thesis, angle, audience

- **Thesis:** You do not pick a platform by brand. You pick it by the one limit you hit, and each of Shopify Plus, BigCommerce Enterprise and custom WooCommerce removes a different limit while adding a different cost.
- **Angle:** limit-first mapping. Seven ceilings (checkout logic, API throughput, variant and catalog caps, B2B rules, multi-store, ownership and code control, team and cost shape). Each is mapped to the path that removes it, using documented numbers only. Then a "do not replatform yet" test and migration risk.
- **Why defensible:** no live Virtina post answers "which limit, which path". The three platforms really do differ on exactly these axes (checkout is Plus-gated on Shopify, API is plan-tiered on both SaaS options, ownership is Woo's only moat).
- **Why now:** Shopify's checkout upgrade deadline (August 26, 2026 for non-Plus Thank you and Order status pages, F10) has passed. BigCommerce renamed its plans in June 2026. Searchers are rechecking tiers.
- **Why Virtina:** it builds on all three (service pages exist for each), so fairness is credible. It must still be fair: no tilt toward Woo.
- **Reader:** an owner or ops lead who already knows their current platform and has hit a wall. Do not explain what Shopify or WooCommerce is. Plain language, short sentences, jargon only where the audience file allows (API, GraphQL, HPOS, 301).

## 4. Structure (Format D)

Word target: about 3,200 (range 2,800 to 3,300). Standard Template order: Summary, Introduction, TOC, body, PAA, Conclusion, FAQ, bio. H2 body sections: 9. Minimum 6 H3 across the article (plan has 21). Every H2 first sentence answers its question. Sentence case. No em dashes.

**Summary (about 100 words).** Open with the answer, then one quotable line the creator can lift: "Pick the platform that removes the limit you hit, not the one with the biggest name." Use research section 1 as the base, rewrite with the BigCommerce naming and "checked November 2026". Must state: Plus for managed checkout control and a lean team; BigCommerce Enterprise for API volume, storefronts and built-in B2B in a hosted platform with a sales-quoted price; custom WooCommerce for code and data ownership with a team to run it; stay put if a plugin, cleanup or hosting fixes it.

**Introduction (about 120 words).** Name the moment: the store works, and then a specific thing stops it (a checkout rule, an API sync that lags, a variant count). State what the article does (maps the limit to the path, with dated numbers) and what it skips (feature tours, B2B quote depth). No links in the intro.

**TOC** (Template C, from toc-working-template.html). Items = the nine H2 texts plus PAA, Conclusion, FAQ.

**H2 1. Which platform should you choose when you outgrow your current one?** (about 250 words)
- First two sentences: the direct answer by limit (Plus = checkout logic with a lean team; BigCommerce Enterprise = API volume, many storefronts, hosted B2B; custom WooCommerce = code and data ownership with a team). Then "stay put if the limit is a plugin, hosting or theme".
- H3 "What is the short answer by limit?" A 3-row mini table (Template N): Limit hit | Path that removes it | What you add. Use only verified cells.
- H3 "When is none of the three the right move?" 2 sentences leading to H2 8. Decision rule line.

**H2 2. Which limit did you actually hit?** (about 600 words, the diagnostic core)
- Open: you hit one of five limits, find yours before you compare prices.
- H3 "Is checkout logic the limit?" Shopify: advanced checkout customisation, apps changing information/shipping/payment pages, and Checkout Branding API are Plus-only; Functions in custom apps are Plus-only, public App Store apps with Functions work on any plan (F5, F6). BigCommerce: Checkout SDK builds a custom checkout page in vanilla JavaScript (F19; do NOT add PCI or auto-update consequences). WooCommerce: full code control. Decision line.
- H3 "Is API or sync throughput the limit?" Shopify GraphQL Admin restore rates: Standard 100, Advanced 200, Plus 1,000, Shopify for enterprise 2,000 points per second; single query cap 1,000 points (F7). BigCommerce REST: Core and Growth 20,000 per hour (150 per 30 seconds), Scale 60,000 per hour (450 per 30 seconds), Performance "unlimited, subject to API terms", and the API page says infrastructure limits can still apply (F13). WooCommerce: Store API docs mention no rate limit; your limit is your hosting (F23, phrase as "docs list none"). Do NOT put a BigCommerce number on the top tier, do NOT compare the two units (points per second vs requests per hour) as if equal. State they are different units. **IMAGE 1 goes after this H3.**
- H3 "Are catalog and variant caps the limit?" Shopify: 2,048 variants and 3 options per product; Plus-only Combined Listings add up to 3 more options; 500,000+ variant stores limited to 10,000 new variants per day via app or CSV, Plus exempt; some themes and apps struggle past 100 variants (F8). BigCommerce: 600 variants per product, 250 option values per option, 250,000 products per Stencil storefront, 100 inventory locations on Performance versus 4 on Core (F14; confirm page age before publish). WooCommerce: no platform cap published in sources checked.
- H3 "Are B2B rules the limit?" 4 sentences max. State B2B is on Shopify Basic and up with unlimited B2B catalogs on Plus (F9, the primary part only), BigCommerce B2B Edition adds company accounts, sales quotes, invoice management, roles (F18, "enabled by contacting BigCommerce support", no plan tier stated). Link to 43907 for quotes, price lists and company accounts. NOTHING from 43907's unverified internals (the three markets, the deposits, the hierarchy numbers) is repeated.
- H3 "Is multi-store the limit?" Shopify Plus: up to 9 expansion stores (each live one needs a theme license), up to 200 locations, up to 25 headless storefronts (F4). BigCommerce Multi-Storefront: one catalog, many storefronts, marketplaces, POS; up to 8 Stencil and 15 Catalyst storefronts depending on plan (F17, F14). WooCommerce: "Not verified in sources checked", say that plainly; do not claim multisite features.
- End with one decision rule: if two or more of these limits are hit, count them; the path that clears the most wins.

**H2 3. How do Shopify Plus, BigCommerce Enterprise and custom WooCommerce compare side by side?** (about 280 words)
- First sentence: they differ most on checkout control, API ceilings and who runs hosting. Then the full comparison table (spec in section 5) plus "Source: vendor pages and docs, checked November 2026."
- H3 "How should you read the table?" 3 short sentences: "not published" means no figure was found on the vendor's pages. Vendor marketing claims (Shopify's 33% lower TCO, 20% faster implementation, 1.4x and 2.4x render claims, F12) are NOT used as facts. Optional: one sentence that Shopify's own TCO study is Shopify-commissioned, only if the creator wants an honesty line. Default: leave out.
- Decision line.

**H2 4. What does each path cost in shape, not just price?** (about 330 words)
- First sentence: Plus costs a fixed monthly fee, BigCommerce Enterprise is a contract with no published price, and WooCommerce costs hosting, extensions and developer hours. Do not give a 12-month total (44098 owns that format).
- H3 "What does Shopify Plus charge?" $2,500 per month on a 1-year term or $2,300 on a 3-year term (US), "subject to change", a possible variable platform fee on higher volume with no published percentage; third-party payment provider fee 0.2% on Plus (F1, F2, F3). Say "Shopify does not publish the variable fee rate."
- H3 "What does BigCommerce Enterprise charge?" Not published in the sources checked. BigCommerce's pricing page returned an access error for the research fetch, so do NOT say "custom quote" as a fact about the vendor. Safe wording: "BigCommerce does not publish a top-tier price in its documentation." Open Payment Provider fee is waived under contracted terms; self-serve plans pay it, rate not stated (F15). **IMAGE 2 goes after this H3** (or after H3 on Plus; place so the image sits between the two SaaS H3s and the Woo H3).
- H3 "What does custom WooCommerce cost?" Core is free, GPL-2.0 (F20). WooCommerce's own page puts hosting at about $25 to $350 per month, extensions about $29 to $299 per year each, and processors charge their own fees (F21, attribute to WooCommerce). Virtina cost bands (bug fix $100-$800, hourly $50-$100, maintenance from $400 a month) via the cost page (F25), as Virtina's own figures. Link /woocommerce-development-cost/. Link 43728 once for transaction-fee detail between Woo and BigCommerce.
- Decision line: compare shape (flat plus variable, contract, infrastructure plus hours) against your own GMV and your current app and plugin bill.

**H2 5. How much control do you trade for a managed platform?** (about 250 words)
- First sentence: on Shopify Plus and BigCommerce you trade code control for a vendor who runs hosting and updates, and on WooCommerce you keep the code and run everything yourself.
- H3 "What do you give up on Shopify Plus?" Checkout and Functions behaviour sits inside Shopify's extensibility model, not your server. Shopify states PCI DSS Level 1, SOC 2 Type II and SOC 3 (F11) and that merchants keep their own privacy-law duties. **Link 1 to /platforms/shopify-development-services/ here** (anchor "Shopify development services").
- H3 "What do you give up on BigCommerce Enterprise?" Hosted SaaS with open-API and Checkout SDK customisation. Say only what F19 supports. No security, PCI or portability claims (not opened). **Link 1 to /platforms/bigcommerce-development-services/ here** (anchor "BigCommerce development services").
- H3 "What do you take on with custom WooCommerce?" You own hosting, updates and security (F24, flagged inference from the self-hosted model; word as "the site owner, not the platform, carries"). Orders volume: HPOS stores orders in dedicated tables, default for new stores since WooCommerce 8.2 (F22), qualitative only, no benchmark. **Link to /platforms/woocommerce-development-services/** (anchor "WooCommerce development company"). Do NOT state PCI scope for Woo.
- Decision line: "If nobody on your team will own patching and uptime, managed wins."

**H2 6. What do migration time and risk look like?** (about 300 words)
- First sentence: the main migration risks are lost URLs, mismatched data and broken integrations, whichever platform you pick, and the risk is highest in peak season.
- H3 "Which parts of a replatform break most often?" Four short items in prose: 301 redirects, customer and order history, integrations (ERP, PIM, 3PL, tax), payment tokens and gateways. No numbers (none sourced). Say a project plan and a redirect map decide the outcome.
- H3 "How does the path change the risk?" Plus and BigCommerce: data mapping into a fixed model, apps for gaps. WooCommerce: data mapping plus infrastructure setup and a performance baseline. Link /shopify-migration-services/ ("Shopify migration services") and /ecommerce-replatform/ ("eCommerce replatforming"). Do not quote a duration (the 2 to 4 week figure came from a search summary of Virtina's own page, not read; leave it out).
- **IMAGE 3 goes after the first H3.**
- Peak season: "Avoid cutover within about 90 days of your peak" is the judgement flagged in the research. Phrase as Virtina's recommendation, not a fact.
- Decision line.

**H2 7. What team do you need after the move?** (about 150 words)
- First sentence: Shopify Plus fits a lean team, BigCommerce Enterprise needs a developer for B2B and API work, and WooCommerce needs developers plus ops for hosting and security. Short, prose, no bullets. One H3 only if over 200 words (no, keep under 200, no H3). Decision line.

**H2 8. When should you not replatform at all?** (about 200 words)
- First sentence: do not replatform when the limit is a plugin conflict, slow hosting or an unoptimised theme.
- H3 "What is the do-nothing test?" Template F bullets (genuinely list-shaped): the limit is a plugin conflict; the feature is already unlocked on a plan you do not use yet (Shopify B2B is on Basic and up, so Plus may not be needed); you cannot staff the destination; revenue does not cover fees plus the project inside 12 months (judgement, not a sourced stat); a peak season is within about 90 days (judgement). Link to the slow-store diagnostic post `/woocommerce-b2b-performance-fix/` (42074) is allowed only for Woo stores; skip if link count is full.
- Decision line.

**H2 9. How do you make the call in five steps?** (about 200 words) Numbered steps (Template F-style list or ordered prose): 1 name the limit; 2 check if a plan, plugin or hosting change fixes it; 3 count how many of the seven limits apply; 4 price the shape against GMV and team; 5 ask a partner to scope the move. **Link 2 to Shopify page** (anchor "Shopify store development") **and link 2 to BigCommerce page** (anchor "BigCommerce experts"), each in a one-sentence "where this fits" line. No sales language.

**PAA (4 questions, each 2 to 3 short sentences, direct answer first, no links).**
1. Is Shopify Plus worth it for a growing store?
2. Is BigCommerce Enterprise better than Shopify Plus for API-heavy stores?
3. Can WooCommerce handle enterprise order volume?
4. How long should you wait before replatforming?
(Q1 and Q4 are judgement answers: tie Q1 to the limit test and the 0.2% and fixed-fee facts only; tie Q4 to "when the same limit blocks work for two quarters" labelled as Virtina's rule of thumb. Q3: HPOS qualitative claim only, no orders per hour.)

**Conclusion (about 100 words, white text on #00d5c0, no links).** Restate the thesis, the three-way split, and the "do not replatform yet" test. Close on the quotable line again in new words. No CTA button; no promotional language.

**FAQ (7 questions; each answer ONE paragraph, max 3 sentences, never split into two blocks; no links).**
1. What is the difference between Shopify Plus and BigCommerce Enterprise?
2. Did BigCommerce rename Enterprise? (renamed Performance, June 2026, confirm before publish)
3. How much does Shopify Plus cost per month?
4. Does BigCommerce publish its Enterprise price?
5. Is WooCommerce free for enterprise stores?
6. Do I need Shopify Plus to run B2B on Shopify? (answer from F9: B2B is available on Basic, Grow, Advanced and Plus; unlimited catalogs on Plus; defer detail to the B2B article without a link here)
7. When should I not replatform?
Optional 8th: "Can I move between these platforms later?" only if answer stays inside the fact bank (it does not for data portability, F-list item "Data portability not opened"), so DROP it.

## 5. Comparison table spec (Template N, full inline styles)

Columns: Criterion | Shopify Plus | BigCommerce Enterprise (Performance) | Custom WooCommerce. Under it: "Sources: vendor pages and docs, checked November 2026." Identical neutral wording across rows. Put "Not published" in a cell when the figure is absent. No ticks, crosses or winner marks.

| Criterion | Shopify Plus | BigCommerce Enterprise | Custom WooCommerce |
|---|---|---|---|
| Pricing model | $2,500/month (1-year) or $2,300/month (3-year); variable fee rate not published | Not published in the sources checked | Core free; hosting, extensions and developer hours extra |
| Third-party gateway fee | 0.2% | Open Payment Provider fee waived under contracted terms; rate not stated | No platform fee; processor fees only |
| Checkout customisation | Advanced customisation and Functions in custom apps are Plus-only | Checkout SDK for a custom checkout page | Full code control |
| API limit | 1,000 GraphQL points per second | Unlimited subject to API terms (Performance); 150 to 450 requests per 30 seconds on lower plans | Not published; set by your hosting |
| Variants per product | 2,048 variants, 3 options | 600 variants, 250 option values per option | Not published |
| Multi-store | Up to 9 expansion stores | Multi-Storefront; up to 8 Stencil or 15 Catalyst storefronts, by plan | Not covered in the sources checked |
| B2B | B2B on Basic and up; unlimited catalogs on Plus | B2B Edition: companies, quotes, invoices | Plugins or custom build |
| Hosting and security | Shopify hosts; states PCI DSS Level 1 | BigCommerce hosts | You host and secure |
| Team needed | Lean team; developer for custom apps | Developer for B2B and API work | Developer plus ops |

Do not add: portability row, market-share, speed row, "best for" verdict inside the table. Row "Hosting and security" BigCommerce cell: "BigCommerce hosts" is an inference from SaaS, so the creator may drop the cell text to "Hosted platform" with no security claim.

## 6. Facts allowed (all from the research fact bank, "checked November 2026")

F1 to F9, F11 (security), F13 to F15, F17 to F25 as detailed above. Use F10 (Aug 26, 2026 upgrade) only as a timing note in H2 2 checkout H3, one sentence.
Use plain-text attributions such as "Shopify's checkout extensibility help page" with no link.

## 7. Banned and must-not-do

- No ChatSKU anywhere (body, alt text, links, schema).
- No Shopify Plus variable fee percentage or GMV threshold. No BigCommerce plan prices or top-tier price (including "$1,499"). No BigCommerce API number on the top tier. No "BigCommerce has no transaction fees". No PCI claims for BigCommerce custom checkout or WooCommerce. No Woo orders-per-hour. No Shopify Plus-versus-Woo speed claim. No market-share or "X% outgrow" stat. No Shopify TCO 33% or speed multiples as facts. No Baymard 48%.
- No competitor agency names or links. No external links to shopify.com or bigcommerce.com. Max 2 externals (woocommerce.com/pricing/, developer.woocommerce.com HPOS).
- No re-covering of quotes, price lists, company accounts, net terms, ERP depth (link 43907). No Woo vs BC transaction-fee detail (link 43728). No Magento.
- No H2 wording from neighbours: "How do they compare at a glance?", "What are the signs you have outgrown...", "What does each platform really cost over 12 months?", "Can you switch from one to the other later?", "Do you still need Shopify Plus to run B2B?".
- No "our guide", "check out our". No em dashes (all four forms). No banned words (leverage, landscape, ecosystem, navigate, game-changing, "in conclusion").
- Sentences max 20 words. Paragraphs max 3 sentences. Prose by default; bullets only for the do-nothing test and the five-step sequence.
- No invented customer example. If a case snippet is wanted, label it "Illustrative example" and keep it generic (no numbers).
- FAQ answers one block each. No links in intro, conclusion, PAA or FAQ.

## 8. Links plan (all slugs verified present in the research fetch or in the user's search list; publisher must recheck 200 with no redirect)

| Section | URL | Anchor (clean noun phrase) |
|---|---|---|
| H2 2 B2B H3 | https://virtina.com/shopify-or-bigcommerce-for-wholesale/ | BigCommerce vs Shopify B2B |
| H2 4 Woo H3 | https://virtina.com/woocommerce-development-cost/ | WooCommerce development cost |
| H2 4 Woo H3 | https://virtina.com/woocommerce-vs-bigcommerce/ | WooCommerce vs BigCommerce |
| H2 5 Shopify H3 (link 1) | https://virtina.com/platforms/shopify-development-services/ | Shopify development services |
| H2 5 BigCommerce H3 (link 1) | https://virtina.com/platforms/bigcommerce-development-services/ | BigCommerce development services |
| H2 5 Woo H3 | https://virtina.com/platforms/woocommerce-development-services/ | WooCommerce development company |
| H2 6 | https://virtina.com/shopify-migration-services/ | Shopify migration services |
| H2 6 | https://virtina.com/ecommerce-replatform/ | eCommerce replatforming |
| H2 9 (Shopify link 2) | https://virtina.com/platforms/shopify-development-services/ | Shopify store development |
| H2 9 (BigCommerce link 2) | https://virtina.com/platforms/bigcommerce-development-services/ | BigCommerce experts |

Internal link count: 10 (limit 5 to 10). Anchors are all unique. `/bigcommerce-migration-services/` was flagged "recheck" in research, so it is excluded. `/ecommerce-platform-migration/` is excluded (not fetched). The two required platform pages are each linked twice, in H2 5 and H2 9 (section 0.4 explains why not the Conclusion). External (2, `target="_blank" rel="noopener noreferrer"`): https://woocommerce.com/pricing/ ("WooCommerce's pricing page", H2 4) and https://developer.woocommerce.com/docs/features/high-performance-order-storage/ ("HPOS documentation", H2 5).

## 9. Image plan (3 body images, 860x452 displayed, file about 1720x904 native crop, JPEG q94+, 4:4:4, no upscaling)

Style: Virtina bright dark-teal and amber split-panel on a monitor, per the 2026-11 image rules. Two panels, left = the problem fact, right = the same section's second fact. Big bold words, no people, no per-platform ticks or crosses, no logos of Shopify, BigCommerce or WooCommerce. No ChatSKU. Each image uses the section's own literal facts. Featured image (1340x512) is a separate task for the creator, not covered here.

1. **After the API H3 in H2 2.** Left panel (dark teal, amber text): "API LIMIT" with "100 POINTS PER SECOND". Right panel: "HEADROOM" with "1,000 POINTS PER SECOND". Small caption under the monitor: "GraphQL Admin, checked Nov 2026". Alt (80 to 150 chars): "Split monitor showing a Shopify GraphQL API limit of 100 points per second beside 1,000 points per second of headroom on a higher plan." Count to confirm 80 to 150.
2. **In H2 4, between the SaaS H3s and the WooCommerce H3.** Left panel: "FIXED PLAN FEE" with "$2,300 TO $2,500 PER MONTH". Right panel: "BUILD YOUR OWN STACK" with "HOSTING + EXTENSIONS + DEVELOPER HOURS". Alt: "Split monitor comparing a fixed monthly platform fee of 2,300 to 2,500 dollars with a self-built stack of hosting, extensions and developer hours."
3. **In H2 6 after the first H3.** Left panel: "OLD URLS" with a column of three sample paths such as "/old-product". Right panel: "301 REDIRECT MAP" with "TESTED BEFORE CUTOVER". Alt: "Split monitor showing old store URLs on one side and a tested 301 redirect map on the other, the core of an ecommerce replatform migration."

Chosen as the three most visual sections (numbers, cost shape, redirect map). Prompts must be section-literal, not metaphor (memory rule 2026-11-05). Image 1 uses F7 numbers exactly as written, so the creator must not alter them. Visually check each at 100% before upload.

## 10. Yoast, categories, other fields

- **Yoast title (52 chars, ends "| Virtina"):** `Shopify Plus vs BigCommerce vs WooCommerce | Virtina`
- **Meta description (150 chars):** `Outgrown your store platform? Match the limit you hit to Shopify Plus, BigCommerce Enterprise or custom WooCommerce, and learn when not to replatform.`
- **Focus keyword:** Shopify Plus vs BigCommerce Enterprise vs WooCommerce
- **Categories:** 79 WooCommerce, 99 Shopify, 338 eCommerce Solution, 415 eCommerce Development. BigCommerce category id not found locally (see 0.6). Check for one at push.
- **Author:** Gigi JK (WP user 9 per memory). **Status:** draft.
- **Semantic terms (10 to 15, weave naturally):** replatforming, GMV, checkout extensibility, Shopify Functions, API rate limit, variant limit, SKU, multi-storefront, B2B Edition, HPOS, total cost of ownership, PCI DSS, headless, ERP integration, 301 redirects, managed versus self-hosted.
- **LLM extractability test:** from the article alone an AI should be able to answer "which platform for which limit", "what does each cost in shape", and "when not to replatform". Summary, H2 1, table and FAQ each carry the answer.

## 11. Locked versus creator judgement

**Locked:** thesis, H1 and the title verbatim, Format D, the nine H2 texts and order, each H2's first-sentence direction, the table rows and cell wording, the fact list and bans, the link table and anchors, the 2 externals, image placements and panel text, Yoast fields, categories, FAQ question list.
**Creator judgement:** H3 wording beyond the seeds (must be descriptive, 6+ total, no "Overview"), sentence polish, the featured image concept, whether to include the optional Shopify-commissioned-study honesty line, how to phrase "judgement" items as Virtina's view.
**Before the build (blocking):** fetch the four unread neighbours and compare H2/H3; confirm the BigCommerce rename page; confirm every link URL 200 with no redirect; run the /pages and /search sweep; produce competitor-analysis-2026-11-19.md; resolve the slug (section 0.1).
