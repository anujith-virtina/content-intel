---
title: What your buyers' chat questions reveal about your B2B catalog, and how to fix the gaps (research notes)
client: chatsku
date: 2026-11-20
topic: Buyer chat questions as a catalog-maintenance and demand signal (post-launch feedback loop)
audience: Owner / sales manager / ecommerce manager at a $1M-$50M manufacturer, distributor or wholesaler
stage: research
slug: buyer-chat-questions-catalog-gaps
---

Checked-as-of date for everything below: 2026-11-20. Tools used: WebFetch and WebSearch only (no Bash, so HTTP status codes were not read directly; "loaded" means the page fetched with real content).

## 0. Uniqueness check (chatsku inventory + live pages)

- Primary subject (the review routine: export, tag, prioritise, fix, measure) is not owned by any existing post.
- Adjacent mentions to AVOID re-covering (link instead):
  - `/who-b2b-catalog-assistant-is-built-for/` (Oct 26 2026) has one paragraph on this: analytics "show what buyers ask about most" and "use that data to fix the catalog". It gives no routine. Do not repeat its measurement list (share answered without a human, after-hours quote requests, time on repetitive questions).
  - Draft `build-or-buy-ai-catalog-assistant-2026-11-05.md` has the one-liner "Who reads the unanswered questions each week?" and "Report what buyers asked". Do not reuse as the thesis.
  - Draft `trade-show-booth-catalog-assistant-2026-10-27.md` says unanswered questions are "a free list of catalog gaps" (booth context). Different context, but avoid duplicate phrasing (8-word rule).
  - Live H2s of the 7 fenced posts were read (section 5). None covers tagging chat questions or a review cadence.

## 1. Problem and subquestions

Problem: a buyer asks a catalog assistant a question the catalog cannot answer cleanly. The question is the cheapest, most specific evidence of a catalog gap. Most teams read chat logs, if at all, to tune the bot, not to fix the catalog.

Subquestions the article should answer (question-style H2 candidates):
1. What do buyers' chat questions tell you that search logs and forms do not?
2. What do you need to export or collect before you start? (and what if your tool cannot export?)
3. How do you tag questions? (a short, fixed tag set: missing spec, unclear unit/pack size/MOQ, cross-reference request, product not carried, price/availability, fit/compatibility, policy/shipping, handoff-worthy sales signal)
4. Which fixes come first? (frequency x deal-stopper likelihood x fix cost)
5. Which fix belongs where? (product data field vs product-page copy vs FAQ vs new SKU/range decision vs sales follow-up)
6. How often should you review, and who owns it? (cadence and owner)
7. How do you know it worked? (before/after count of the same question; repeat-question rate; what it cannot prove)
8. What are the limits? (only buyers who chose to ask; sample bias; privacy; small-sample noise)

## 2. Competitor / SERP scan (what ranks and what is missing)

Queries run: "analyze chatbot conversations ecommerce to improve product pages"; "site search log analysis B2B catalog zero results queries product data gaps"; "Nielsen Norman Group search log analysis".

| Source | Date | Angle | Gap for us |
|---|---|---|---|
| REP AI, https://www.hellorep.ai/blog/ai-chatbot-analytics-ecommerce | pub 2026-06-18, upd 2026-11-18 | Vendor post. Conversations as a dataset, classify drop-off reasons, turn recurring unanswered questions into content briefs, sync topics to Klaviyo | DTC/Shopify Plus only; B2B not addressed; stats are vendor-owned; no tag set, owner or cadence; no B2B units/MOQ/cross-reference/price-tier categories |
| NN/g "Search Log Analysis" https://www.nngroup.com/articles/search-log-analysis/ | 2017-07-30 (Susan Farrell) | Neutral method for site-search logs: top 1,000 terms over 3-6 months, zero-results, longest queries, numeric queries, vocabulary mismatches, review about every 6 months, scrub PII | Predates chat; about keyword queries not full-sentence buyer questions; no B2B catalog fix routing |
| Optimizely https://www.optimizely.com/insights/blog/improving-b2b-ecommerce-search/ | 2025-01-14 | B2B search: analyse zero-result queries, build synonym list from jargon/acronyms/competitor names | Search tuning only, not catalog data fixes or chat |
| Search snippets only (NOT opened, do not cite): ochatbot.com, nutshell.com, dev.to "chat as analytics layer", zipchat.ai | various | Vendor blogs: group questions by product in a spreadsheet, export CSV, group by intent | All B2C/vendor; unverified |

Gap we fill: (1) B2B-specific tag set (units, pack sizes, cross-references, tier pricing, not-carried products); (2) fix-routing (which question becomes which kind of fix); (3) a review cadence with an owner and a measurement that does not overclaim; (4) honest limits. Nobody found pairs chat questions with B2B catalog maintenance.

## 3. ChatSKU verified mechanics (only what the live site states)

| # | Statement on live site | URL | Exact wording (<15 words) |
|---|---|---|---|
| 1 | Analytics on buyer intent exist | https://chatsku.com/ ("Meet Kate" After list) | "Full analytics on buyer intent and behavior" |
| 2 | Before-state: no visibility | https://chatsku.com/ | "No visibility into buyer behavior" |
| 3 | Real-time buyer-intent analytics show top question topics and catalog gaps | https://chatsku.com/who-b2b-catalog-assistant-is-built-for/ (dated Oct 26, 2026) | "Real-time analytics on buyer intent show what buyers ask about most" |
| 4 | ...same post: products with questions but no purchases, unclear catalog | same | "which products get questions without purchases, and where the catalog itself is unclear" |
| 5 | ...same post: fix the catalog | same | "Use that data to fix the catalog, not only to tune the assistant." |
| 6 | Owners see unanswered demand | same | "Owners see the cost of unanswered demand." |
| 7 | Admin dashboard has an Analytics tab | https://chatsku.com/demo/ | Tabs: Overview, Products, Quotes, Orders, Customers, Analytics, Chatbot Settings, Team. A screenshot labelled "Analytics dashboard screenshot" exists; no text explains what it shows. Page has a "Request Admin Demo" button. |
| 8 | Analytics/reporting is a paid-plan feature | https://chatsku.com/chatsku-pricing/ | Subscription and Performance Based list "Analytics and reporting"; Free Trial comparison table marks "Analytics & reporting" not included. Subscription from $2,500 one-time setup then from $299/month; Performance Based 0.75% of ChatSKU revenue (published prices, checked 2026-11-20) |
| 9 | Lead/quote capture | https://chatsku.com/ | "captures the lead, or builds the quote before the call ends" |
| 10 | Demo runs on a sample industrial supplies catalog | https://chatsku.com/demo/ | "a live widget running on a sample industrial supplies catalog" |
| 11 | Existing data stays in place | https://chatsku.com/one-line-of-code/ | "Your existing data stays yours." (page says nothing on analytics/logs) |

Note on /features/: the fetched page returned no feature list or analytics statement. Do not cite it for analytics.

### UNKNOWN list (the live site does not say; do not state)
- Whether full conversation transcripts are viewable or stored, and for how long (retention).
- Whether there is any export (CSV/API) of conversations or analytics.
- Whether questions are auto-tagged/categorised, or auto-clustered into topics.
- Whether the dashboard has a specific "unanswered questions" or "could not answer" report (sites speak of "unanswered demand" and "questions without purchases" only in general terms).
- Whether analytics can be filtered by product, date, customer group or by after-hours.
- Whether product-level "questions without purchases" is a named report or a described outcome.
- What "real-time" means technically (refresh rate).
- Any alert, email digest or weekly report.
- Whether the Free Trial shows any conversation view (pricing page says analytics/reporting is not included).
- Privacy/PII handling of chat logs (Privacy Policy not read).
- Any ChatSKU benchmark such as typical unanswered rate, top question types, or customer results.

Consequence for the draft: write the routine tool-agnostic ("whatever your assistant, site search or inbox gives you: a list of buyer questions, with dates and the product page involved"), and mention ChatSKU only in the cited terms of rows 1 to 8. Avoid describing screens or exports. Suggest a "request admin demo" step as the way to see the real dashboard.

## 4. Primary / authoritative external sources

### Usable (verified at source)

1. NN/g, Susan Farrell, "Search Log Analysis", published 2017-07-30. https://www.nngroup.com/articles/search-log-analysis/
   - Calls site-search log analysis "one of the biggest missed opportunities in UX research" (14 words, verbatim).
   - Method steps: top 1,000 terms across 3-6 months; annotate unknown terms, terms the site does not offer, synonyms/clusters; sort by user ID then time to see repeat related searches (earlier ones likely failed; validate by rerunning searches and checking purchase/cart data); zero-results; longest queries (often full-sentence questions); frequent numeric queries (often product numbers); review logs about every 6 months; remove PII before sharing, destroy logs after analysis. Sheet columns suggested: Recommendation, Owner, Status, Preferred Target URL.
   - Market: general UX, not B2B-specific. Examples (11,750 searches for "heating pads" / 13 purchases) are illustrative, NOT study results; do not cite those numbers.
2. Baymard Institute, Edward Scott, "B2B Electronic Components & Machinery" launch, 2024-05-08. https://baymard.com/blog/b2b-electronic-components-machinery-launch
   - Scope: 2,500+ hours; 168+ one-to-one moderated sessions; 15 sites (7 manufacturer, 8 distributor); B2B professionals; 1,100+ medium-to-severe issues distilled into 275+ guidelines; desktop only. B2B.
   - Findings usable (qualitative): missing datasheets blocked verification; stock quantity gaps; missing information "often led to users abandoning the product" (paraphrase; no percentage); attributes shown for only some products make comparison harder; MOQ belongs with price in listing tables; compatible parts info is a listed required element. Does NOT cover product Q&A.
3. Baymard, "Product Descriptions", published 2021-03-09, no update date. https://baymard.com/blog/product-descriptions
   - Sentence: "Users will often abandon a product when important information is missing from the product description." No percentage. Market not labelled; examples are consumer retail, so treat as B2C. Prefer source 2 for B2B.
4. Google Analytics Help, "[GA4] Enhanced measurement events" https://support.google.com/analytics/answer/9216061?hl=en (no page date shown; page footer 2026)
   - `view_search_results` fires when a user lands on a results page identified by a URL query parameter. `search_term` populates the Search term dimension. Default detected keys: q, s, search, query, keyword; others can be added. Relevance: only for the site-search companion step; does not capture chat questions. Note: https://support.google.com/analytics/answer/9267735 does not mention view_search_results and was not usable for this.
5. Optimizely, Olivia Kehna, 2025-01-14. https://www.optimizely.com/insights/blog/improving-b2b-ecommerce-search/
   - Advice: start by analysing zero-result searches; look for random product numbers, misspellings, synonyms; build a synonym list from jargon, acronyms, abbreviations, competitor brand names. Vendor (sells search); B2B; advice, not data. Its stats (41%, 64%) are secondhand from MasterB2B 2024 and the Torrco result is vendor-owned: DO NOT USE.

### Checked and rejected / not verified
- VML "State of B2B Site Search" (claimed "almost 80%" of B2B sites without an adequate zero-results experience): page returned HTTP 403 to WebFetch. Figure seen only in a search summary. UNVERIFIED, do not use.
- "10-15% zero-result queries typical, under 5% well-run": one vendor blog (Constructor), seen in search summary only. UNVERIFIED, do not use.
- REP AI figures (37.1% drop-off from lack of product information; 110 million sessions): vendor-owned, DTC/Shopify Plus. Do not use as evidence for B2B. Could be mentioned only as "vendor-reported, B2C" if at all; recommend omit.
- GS1 or similar data-attribute standards: not researched in depth (the post is about operating routine, not attribute standards). Existing post `/erp-export-ai-agent-ready/` already owns GTIN/UOM/UNSPSC/ETIM ground. Link instead.
- Baymard 48% stat: banned (project memory). Not used.

## 5. CLAIM-TO-SOURCE REGISTER

| Claim | Source URL | Source date | Confidence | Caveat |
|---|---|---|---|---|
| Analysing site-search logs is called "one of the biggest missed opportunities in UX research" | https://www.nngroup.com/articles/search-log-analysis/ | 2017-07-30 | High (verbatim) | Search logs, general UX, 2017; use as method origin, not B2B proof |
| Search-log method: top 1,000 terms over 3-6 months, annotate unknown/not-offered/synonym clusters | same | 2017-07-30 | High | Keyword queries, not chat; adapt |
| Longest queries are often full-sentence questions showing how people describe needs | same | 2017-07-30 | High | Our inference that chat questions fall in this category is labelled inference |
| Frequent numeric queries are often product numbers | same | 2017-07-30 | High | Supports part-number cross-reference tagging |
| Repeated related searches suggest the earlier one failed; validate before acting | same | 2017-07-30 | High | NN/g says validate; mirror that caution |
| Remove PII before sharing logs; destroy logs after analysis | same | 2017-07-30 | High | Not legal advice; ChatSKU retention policy UNKNOWN |
| Review logs about every 6 months | same | 2017-07-30 | High | For search logs; our chat cadence (weekly/monthly) is our recommendation, not NN/g's |
| Baymard B2B study: 15 sites, 168+ sessions, 275+ guidelines, B2B professionals | https://baymard.com/blog/b2b-electronic-components-machinery-launch | 2024-05-08 | High | Electronic components and machinery only; desktop only; qualitative |
| Missing info often led B2B users to abandon the product | same | 2024-05-08 | High (qualitative) | No percentage exists; never attach one |
| Missing datasheets blocked verification | same | 2024-05-08 | High | One participant quote; electronic components |
| Attributes present for only some products make comparison harder | same | 2024-05-08 | High | Listing tables |
| MOQ belongs with price in B2B listing tables | same | 2024-05-08 | Medium | Stated as key general fields; do not over-claim |
| GA4 `view_search_results` collects `search_term` | https://support.google.com/analytics/answer/9216061?hl=en | undated (2026 footer) | High | Search only, not chat |
| ChatSKU offers buyer-intent analytics (named wording) | https://chatsku.com/ ; /who-b2b-catalog-assistant-is-built-for/ | 2026-10-26 (post) | High as "site states" | See UNKNOWN list; no screen details |
| Analytics/reporting not in Free Trial; included in both paid plans | https://chatsku.com/chatsku-pricing/ | checked 2026-11-20 | High | Pricing can change; recheck before publish |
| Optimizely: start with zero-result searches; build synonym list incl. competitor names | https://www.optimizely.com/insights/blog/improving-b2b-ecommerce-search/ | 2025-01-14 | Medium | Vendor advice; no data |
| Chat-question sampling is biased (only buyers who chose to ask) | none (our reasoning) | n/a | Inference | Label as inference, not fact |

## 6. Verified internal link candidates

HTTP status was not readable (WebFetch). "Loaded" = page fetched with expected title/H2s on 2026-11-20. Redirects within chatsku.com cannot be ruled out; canonical slugs from MUST-FOLLOW-RULES were used. Publisher MUST re-run an HTTP-status and redirect check (curl with browser User-Agent) before push.

| Anchor (2-5 words) | URL | Status | Purpose / where to link |
|---|---|---|---|
| zero-result search cost | https://chatsku.com/traditional-b2b-product-search-fails/ | Loaded (H2 "What does a zero-result page actually cost you?") | Hand-off for why keyword search fails; we do not re-explain |
| part number cross-reference | https://chatsku.com/part-number-cross-reference/ | Loaded | When tag = cross-reference request; link to record design |
| minimum order quantity | https://chatsku.com/minimum-order-quantity-b2b/ | Loaded | When tag = units/pack size/MOQ question |
| ERP export check | https://chatsku.com/erp-export-ai-agent-ready/ | Loaded | Fixing field-level data (UOM, duplicates) at source |
| catalog readiness checks | https://chatsku.com/is-your-b2b-catalog-ready-for-ai-chatbot/ | Loaded | Pre-launch counterpart; our post is post-launch |
| 7-day inquiry count | https://chatsku.com/inquiry-tracking-seven-day-count/ | Loaded | Counting method; borrow nothing, link for counting |
| catalog readability audit | https://chatsku.com/b2b-catalog-ai-agent-readability-audit/ | Loaded (H1: "We tested 20 real B2B catalogs...") | Optional; adjacent, lowest priority |
| who the assistant is built for | https://chatsku.com/who-b2b-catalog-assistant-is-built-for/ | Loaded | Source of the "fix the catalog" analytics wording |
| see the live demo | https://chatsku.com/demo/ | Loaded | CTA target (button). Demo shows Analytics tab |
| start a free trial | https://chatsku.com/signup/ | NOT CHECKED | Listed in MUST-FOLLOW-RULES; verify |
| tiered B2B pricing | https://chatsku.com/one-catalog-a-thousand-prices-making-tiered-b2b-pricing-work-online/ | NOT CHECKED (canonical per rules) | For pricing-question tag; verify |

Pricing page link: `/chatsku-pricing/` loaded, but per rules do not promise customer groups/tiered pricing in trials. `/pricing/` banned (redirects).
External link limit: max 2. Candidates: NN/g search-log article and Baymard B2B launch post.

## 7. Original-insight ideas (what we can add)

1. **A tag set built for B2B catalogs**, mapped to fixes: Missing spec -> add a field; Unit/pack/MOQ confusion -> rewrite unit label and add a pack-size field; Cross-reference ask -> add to cross-reference record; Not carried -> range decision (not a data fix); Price/tier ask -> pricing visibility decision; Fit/compatibility -> compatibility field; Policy/shipping -> FAQ; Buying signal -> sales handoff. (Our framework; present as our recommendation, not research.)
2. **Fix-routing table**: question tag | what it tells you | where the fix lives | owner (merchandising / sales ops / ERP admin / sales) | how to check it worked.
3. **A ranking rule**: Frequency x deal-stopping x fix cost. Do the 20-minute field fixes before the range decisions. Mark as our heuristic, no source.
4. **"One question, five fixes" test**: before writing an FAQ, check whether the same question can be eliminated by fixing the data field instead. FAQ is the last resort (our opinion).
5. **The Re-ask test for measurement**: after a fix, count how often the same question reappears in the next 2-4 weeks. A drop is a signal, not proof (no control, seasonality, traffic mix). Separate correlation from causation per the manual.
6. **Review cadence**: 30 minutes weekly for the first month after launch, then monthly. This is our recommendation, labelled as such; NN/g's 6-month cadence is for search logs.
7. **Sales signals**: questions that show purchase intent (quantity, delivery date, "can you ship by") go to sales the same day. Questions about a competitor's part number are cross-reference + demand signal (NN/g notes numeric queries are often product numbers).
8. **Limits section**: only buyers who ask are counted; one buyer repeating a question inflates counts; chat questions miss silent bounces (link to the inquiry-count post for that).

### Hypothetical example (must be labelled "hypothetical, not a client result")
A fastener distributor reviews 40 questions from a month of chats. 11 ask whether a listed price is per piece or per box; 6 ask for a cross-reference to another maker's number; 5 ask for a stainless version the catalog does not list; 4 ask a ship-by-date question. Fixes: add a "sold per" and "pack size" field (data), add a cross-reference row (data), decide on stainless range (business), route ship-by questions to sales (handoff). Numbers are invented for illustration, no outcome is claimed.

## 8. First-party evidence in the repo

Searched `clients/chatsku/reference` and `clients/chatsku/output/drafts` for real metrics (analytics, conversation, pilot, case study, our customers). Result: **no first-party conversation data, customer metrics or approved case study found**. The only "real data" in the repo is post 299 (Format F, labelled in the inventory; not re-verified here) and the audit in 2869 (20-catalog readability test, about catalog readability, not chat questions). Therefore the worked example must be a clearly labelled HYPOTHETICAL. If the user can supply anonymised, approved question counts from a real ChatSKU account, replace the hypothetical (evidence ladder rung A).

## 9. MUST NOT claim

- That ChatSKU exports conversations, auto-tags questions, clusters topics, shows an "unanswered questions" report, filters by product, emails digests, or retains transcripts for any period (all UNKNOWN).
- That analytics are in the free trial (pricing page says not included). Do not promise tier pricing/customer groups in trials.
- Any percentage for B2B abandonment from missing info (Baymard gives none). Never the 48% Baymard stat.
- The 12.3% vs 3.1% chat-engaged conversion, 70% abandonment, or 1.8%/2.4% conversion figures recorded in the inventory for posts 266/251 (unsourced here; do not reuse).
- REP AI's 37.1%, "110 million sessions", Optimizely's 41%/64%/Torrco, "10-15% zero-result", "almost 80%" VML figure (vendor-owned, secondhand or unverified).
- NN/g's illustrative examples (11,750 / 13 purchases; 27,840 searches) as real study data.
- That fixing a gap raised sales, conversion or revenue. At most: "the same question appeared less often."
- That chat questions represent all buyers (they do not).
- That the review "guarantees" AI visibility or rankings.
- That ChatSKU replaces the sales team; no "AI-powered" filler; no "chatbot" alone (use "AI catalog assistant"); no em dashes; no competitor names or links; max 2 external links.
- Do not describe ChatSKU's dashboard visuals beyond the tab names.

## 10. Notes for the analyzer

- Suggested format per rules: not Format A for more than 1 of the next 3. A Format D (playbook/phases) or B fits; the analyzer must pick and record.
- Fit with brand.md owned themes: loosely "Catalog-to-chat without site rebuilds" and analytics ("real-time analytics on buyer intent" is a listed product feature). No owned-theme conflict, but it is a retention/after-launch angle; analyzer should confirm the CTA ("See the live demo" with the Analytics tab; "Request Admin Demo" is the honest next step for seeing the dashboard).
- Pricing page recheck before publish; "Analytics and reporting" is a paid-plan item, so the CTA to a free trial must not imply analytics access.
