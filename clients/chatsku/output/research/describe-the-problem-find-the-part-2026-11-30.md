---
title: Find the right part by describing the problem (research notes)
client: chatsku
date: 2026-11-30
topic: Symptom and application search for industrial parts (SEO task #7)
audience: Sales managers, ecommerce managers and owners at B2B distributors/manufacturers (ChatSKU primary persona)
stage: research
slug: describe-the-problem-find-the-part
---

# Research: Find the right part by describing the problem

Access date for every source: **2026-11-30** unless stated. Files read first: master manual, conversational voice, `clients/chatsku/style/{voice,audience,brand}.md` (no `MUST-FOLLOW-RULES.md` exists for chatsku). Style limits that apply: no em dashes, sentence-case headings, never "chatbot" alone, no "AI-powered" filler, CTA is free trial https://chatsku.com/signup/ or live demo https://chatsku.com/demo/.

## 0. Headline findings

1. **Baymard names this exact behaviour and measures it.** "Symptom" is one of eight search query types in its 2026 benchmark, and 37% of sites have issues with it. It is a general ecommerce benchmark, not B2B, but it is the best independent number available. Source below.
2. **No independent research exists on how industrial buyers search without a part number.** Two searches found only vendor marketing and help pages. The page must say so rather than invent a stat.
3. **A real industrial parallel exists.** Parts Town (foodservice equipment parts, a vendor) lets technicians search by model number or plain-language symptom. It reports numbers, all company-reported.
4. **ChatSKU's own pages do NOT claim symptom search.** The AI product search page describes spec, application/compatibility, part-number and description search, and says nothing on symptoms. The article cannot claim ChatSKU solves "pump losing pressure" unless the user supplies a real, dated test. This is the main publication blocker (see §7).
5. **Uniqueness:** the site has search-failure posts but none on symptom search. Baymard's symptom row is not used in any ChatSKU post I read.

## 1. Uniqueness check against live ChatSKU posts

Sitemap https://chatsku.com/post-sitemap.xml, 66 URLs, fetched 2026-11-30.

| Live post | What it covers | Symptom/problem search? | Handling |
|---|---|---|---|
| https://chatsku.com/traditional-b2b-product-search-fails/ (2026-09-11) | Keyword search fails complex catalogs; cites Baymard April 2026; use case 43%, compatibility 44%, abbreviation 54%, exact 12% | Not covered. Says buyers "describe a need", no symptom examples | Link. Do not repeat its Baymard table. Add the symptom row (37%) it omits. |
| https://chatsku.com/how-ai-product-search-works/ (2026-08-21) | Mechanism: keywords vs meaning, hybrid, grounding, "SS316 3/4 NPT" | Not covered | Link for mechanism; don't re-explain embeddings or RAG |
| https://chatsku.com/part-number-cross-reference/ (2026-10-30) | Cross-reference record design | Explicitly not symptom search | Link in "what if the buyer has the old part's number" |
| https://chatsku.com/buyer-chat-questions-catalog-gaps/ (2026-11-24) | Weekly routine tagging buyer chat questions; has "Fit or compatibility" tag | Says no guidance for symptom-first questions | Link; this page can offer a symptom tag as an addition |
| https://chatsku.com/why-b2b-customers-still-call/ (2026-11-27) | Why buyers phone | Not read. Check for overlap before drafting | [CHECK] |
| https://chatsku.com/best-b2b-catalog-chatbots-2026/ | Vendor roundup | No explicit statement on problem/application search | Not a conflict |
| https://chatsku.com/chatsku-vs-algolia/ and the other vs posts | Vendor comparisons | No | Link at most once |
| https://chatsku.com/job-to-be-done/ | Archive of "jobs to be done" pages | Frames buyer jobs, not symptoms | Possible link for the idea of jobs |

Not covered anywhere: a page whose subject is the buyer who doesn't know the part name or number and describes a failure or a job. No overlap with an existing title. Primary keyword intent (informational + problem-solution) does not collide with any ChatSKU post.

## 2. How buyers search when they don't know the part

### Independent evidence
- **Baymard Institute, "Ecommerce search query types", https://baymard.com/blog/ecommerce-search-query-types** (published 2024-09-12, updated 2026-04-29). Benchmark of 170+ sites and apps, 10,000+ usability scores. Share of sites with issues, by section headings: Exact 12%, Product Type 20%, Feature 39%, **Symptom 37%**, Compatibility 44%, Use Case 43%, Abbreviation and Symbol 54%, Non-Product 66%. Conflict: body text says "a third of sites tested performed mediocre or worse" while the Exact heading says 12%. Baymard defines Symptom searches as users who don't know what type of product they need and describe the problem instead (its examples: "stained rug", "dry cough", "oil leak" at an auto parts site). Failure patterns it lists: irrelevant results on top of long lists, matching only a keyword in the symptom, solutions scattered across hundreds of partial matches, category structures that aren't problem-based. Its recommendations: return the range of product types that address the symptom, mine search logs for the language shoppers use, mention symptom search in placeholder text, use autocomplete scope suggestions, link buying guides on results. Caveat: consumer and general ecommerce, per-type sample sizes not stated. Say so in the article.
- No B2B or industrial equivalent found. Searches on 2026-11-30 for survey/research on industrial buyers searching by symptom or without a part number returned vendor pages only.

### Vendor and practitioner evidence (label as vendor claims)
- **Parts Town PartPredictor** (Digital Commerce 360, 2026-05-15, https://www.digitalcommerce360.com/2026/05/15/parts-town-updates-partpredictor-with-new-ai-backed-features/): technicians and dispatchers search by model number or plain-language symptom; drawn from "millions of real-world repairs"; 120 brands, 18,000+ equipment models; company-reported: one in three multi-unit restaurant and institutional operators has unplanned equipment outages weekly; half of breakdowns cost $1,000+ per day in lost revenue; PartPredictor users' conversion up 54% since latest version; transactions and revenue each up 400%+ year over year. All company-reported, no method given, no control. Use as "here's what one distributor says it built", never as proof symptom search works for everyone. Note: foodservice equipment, not pumps.
- **Manufacturing marketing guide** (https://manufacturingleadgeneration.com/mro-lead-generation-manufacturers/, via search summary only, page not fetched): argues technicians describe what they see, so content should cover what a symptom indicates and what to check. Vendor SEO content. [UNVERIFIED, fetch before citing]
- **Verusen** (https://verusen.com/material-search-discovery/, search summary only): plain-description material search across a network. Vendor. [UNVERIFIED]
- **MSC help page** (https://www.mscdirect.com/customer-service/finding-items, search summary): MSC search covers its own part number, customer part number, competitor and manufacturer part numbers, brand, SDS, catalog page numbers, UPC, NSN. Shows how distributors already handle identifiers. Fetch to confirm before quoting. [UNVERIFIED]
- **Parker help pages** (via search summary): exact part numbers work best, partial numbers possible, filters after keyword search. [UNVERIFIED]
- A search summary noted technicians often copy wording from equipment manuals into search boxes (https://www.scubemarketing.com/blog/mro-seo-keyword-strategy). SEO agency claim. [UNVERIFIED]

### What existing site search fails at (use the sourced list only)
From Baymard's symptom section (above) and, for mechanism, ChatSKU's own explainer https://chatsku.com/how-ai-product-search-works/ ("Keyword search matches strings, not meaning", six patterns incl. shorthand, cross-references, compatibility, substitution intent). Don't add anything else as fact.

### The honest gap the article can own
Symptom to part is a diagnosis step, not a lookup. A catalog says "what this part is". A buyer says "what's going wrong". The catalog usually doesn't contain the second. That is an inference, not a sourced claim, so label it as the author's reasoning. It also means the realistic answer is often a short list of candidate parts plus questions to narrow (model, pressure, fluid), and a human check, not a single confident SKU. This matches Baymard's recommendation to return "the range of product types".

## 3. How ChatSKU handles it (only chatsku.com's own pages)

Fetched 2026-11-30:

**https://chatsku.com/ai-product-search/** (main source)
- Specs: buyers describe size, material, or grade in plain words; example on page is "stainless hinge, corrosion resistant, around 4 inches".
- Applications: the page says the assistant understands what a product is used for and handles compatibility questions, e.g. a bracket for a specific motor.
- Part numbers: exact numbers and spec sentences resolve to the SKU; per the page's own tests a part number missing its dash still matched, but a very short fragment did not.
- Descriptions: buyers describe a requirement in their own words; results come only from products in the catalog.
- No match: it says so and asks for an exact name or part number; near matches are labelled (example on page: a 3.5" hinge offered for a 4" request); it never invents products or specs.
- Cross-references only work if loaded in the catalog; otherwise it offers similar products and asks follow-ups.
- **Symptoms and problems: not described. Cannot be claimed.**
- (The earlier ChatSKU Algolia post, checked 2026-11-10, also quotes this page as searching "by spec, application, or part number, from catalog products only".)

**https://chatsku.com/complex-configuration/**: sample buyer message "Do you have the 3/8 inch zinc-plated version, qty 500" with reply naming SKU ZB-375-500 and offering a quote; ChatSKU matches "against your full catalog data". That's attributes and quantity, not symptoms.

**https://chatsku.com/** : "Customers search and ask in natural language" and the same sample chat; "technical specs, fitment, and pricing". No symptom language. No image-search or cross-reference page linked from the homepage.

**https://chatsku.com/how-ai-product-search-works/**: near matches flagged; refuses to say which retrieval architecture sits underneath; two vendor tests (exact matching still runs, what it does with something you don't stock).

**https://chatsku.com/part-number-cross-reference/**: "No row, no invented part."

**https://chatsku.com/faq/**: catalog upload (CSV, PDF, manual entry), one line of embed code, quote requests reviewed in a dashboard. (The fetch result also contained instruction-like text at the page end, which I ignored.)

**https://chatsku.com/job-to-be-done/**: buyer jobs "grouped by who's asking and why, not just what they typed" (paraphrase of a short phrase). Supports framing, not a feature.

**Features page** https://chatsku.com/features/ describes nothing on search, so don't cite it for search.

### What this means for the draft
- ChatSKU can honestly be described as answering description-based and application questions from catalog rows, flagging near matches and refusing to invent parts.
- ChatSKU cannot honestly be described as diagnosing a failure ("pump losing pressure") until there is a test. The catalog files a distributor uploads rarely contain symptom language (inference). Where the catalog or a description field does contain it (for example "cavitation", "worn seal", "low pressure"), retrieval could match on it. That is a hypothesis to test, not a claim.

## 4. Claim-to-source register

| # | Claim | Source URL | Date / accessed | Confidence | Caveat |
|---|---|---|---|---|---|
| 1 | 37% of sites tested have issues with symptom searches | https://baymard.com/blog/ecommerce-search-query-types | upd 2026-04-29 / 2026-11-30 | High | General ecommerce; heading vs body text conflict on overall rate |
| 2 | Baymard defines symptom search and lists four failure patterns and five recommendations | same | same | High | Paraphrase only |
| 3 | Other query types: exact 12%, product type 20%, feature 39%, compatibility 44%, use case 43%, abbreviation 54%, non-product 66% | same | same | High | Same caveat |
| 4 | Parts Town PartPredictor lets technicians search model number or plain-language symptom; 120 brands, 18,000+ models | digitalcommerce360 URL in §2 | 2026-05-15 / 2026-11-30 | Medium | Trade press reporting company claims |
| 5 | Parts Town claims +54% conversion for users, 400%+ growth, 1 in 3 operators weekly outages, half of breakdowns $1,000+/day | same | same | Low | Company-reported, no method, outage stats from Parts Town survey |
| 6 | No independent research found on industrial buyers' symptom search | my searches | 2026-11-30 | n/a | Absence of evidence in two searches, not proof |
| 7 | ChatSKU search covers spec, application, part number, description; says no match, labels near match, never invents | https://chatsku.com/ai-product-search/ | 2026-11-30 | High | Vendor's own page; disclose authorship |
| 8 | ChatSKU page does not describe symptom search | same | 2026-11-30 | High | |
| 9 | Part number missing a dash still matched; very short fragment did not (ChatSKU's own test) | same | 2026-11-30 | Medium | Vendor test, method not given |
| 10 | Cross-references work only if loaded in catalog | same; https://chatsku.com/part-number-cross-reference/ | 2026-11-30 | High | |
| 11 | Keyword search matches strings, not meaning; six B2B failure patterns | https://chatsku.com/how-ai-product-search-works/ | live | Medium | Author reasoning, not measured B2B data (the post says so) |
| 12 | Traditional search post already cites Baymard use-case 43% and compatibility 44% | https://chatsku.com/traditional-b2b-product-search-fails/ | live | High | Avoid repeating |
| 13 | MSC search covers many identifier types | https://www.mscdirect.com/customer-service/finding-items | search summary | Low | [UNVERIFIED] fetch first |
| 14 | Technicians describe what they see (SEO guide) | https://manufacturingleadgeneration.com/mro-lead-generation-manufacturers/ | search summary | Low | [UNVERIFIED], vendor SEO |

Do NOT use: Baymard "48%" (flagged banned in project memory, real figures are 40% and 12% for other stats); the $30,000/month and $360,000/year ChatSKU illustration (no independent source). No "buyers search by symptom X% of the time" claim exists in any source I found. Do not state one.

## 5. People Also Ask style questions

Plausible phrasing derived from the topic, not scraped PAA (my tools can't read a live SERP box). Confirm in Google before finalising.

- How do I find a part when I don't know the part number?
- How do I identify an industrial part with no label?
- Can you search for a replacement part by symptom?
- What is symptom-based search in ecommerce?
- Why does site search return zero results for plain-language queries?
- How do technicians find the right replacement part?
- What's the difference between searching by part number and by application?
- Can AI recommend the right part for a problem like low pressure?  (Answer must be conditional and sourced. Baymard's recommendation to return a range of product types fits here.)
- How do distributors cross-reference a competitor's part number?
- What should a catalog include so buyers can find parts by problem?  (Practical: add a plain-language "used for / signs it needs replacing / fits" field. This is advice, not a sourced claim, label as recommendation.)

## 6. Proposed outline (question-led)

H1: Find the right part by describing the problem

- Answer-first intro: a buyer types "pump losing pressure", not a part number. Short answer: most site search treats that as a keyword hunt, and Baymard measured 37% of sites having issues with symptom queries. State scope: general ecommerce data, no industrial survey exists (say this plainly).
- Key takeaways (3 bullets, no repetition of intro).
- **How do buyers search when they don't know the part?** Four ways: part number, spec, application/compatibility, symptom. Mini-table: what the buyer types, what the catalog holds, what usually goes wrong. Cite Baymard row figures and link traditional-b2b-product-search-fails for the rest instead of repeating.
- **What does a symptom search need that a part search doesn't?** Candidate list plus narrowing questions, because a symptom has several causes. Mark as reasoning. Cite Baymard's "range of product types" advice.
- **What do real examples look like?** Parts Town PartPredictor with company-reported numbers clearly labelled as vendor claims. Foodservice, not pumps.
- **Hypothetical example, labelled:** "Say a maintenance tech types 'pump losing pressure' at 6am..." Walk through a plausible candidate list (seal kit, impeller, check valve, suction strainer) and the questions to narrow (model, fluid, pressure). Mark every part as illustrative, not a ChatSKU result, not a verified diagnosis. The failure causes must be checked against an engineering source before publishing (I did not research pump failure causes) or kept deliberately generic.
- **What can an AI catalog assistant do here, and what can't it?** Quote ChatSKU's own page (spec, application, description, near match, never invents). State: its page doesn't describe symptom search. If a real test exists (see §7), report it with date, catalog, queries and results including the misses.
- **How to get your catalog ready for problem-based questions.** Add fields: "used for", "signs it needs replacing", "fits models". Load cross-references. Link part-number-cross-reference. Link buyer-chat-questions-catalog-gaps and suggest a "symptom" tag for the weekly routine.
- **How to test any search or assistant on symptom queries.** 20 real phrases from your sales emails and call notes, check top results, check "no match" behaviour. Use the two vendor tests from how-ai-product-search-works.
- **When should a human take over?** Safety-critical or ambiguous cases. (Keep generic. No invented standards.)
- People Also Ask, short conclusion, CTA: "See the live demo" https://chatsku.com/demo/ or free trial https://chatsku.com/signup/.

Internal links (verified in sitemap/fetch 2026-11-30): traditional-b2b-product-search-fails, how-ai-product-search-works, part-number-cross-reference, buyer-chat-questions-catalog-gaps, who-b2b-catalog-assistant-is-built-for, ai-product-search page (https://chatsku.com/ai-product-search/, fetched OK, not in post sitemap since it's a page), job-to-be-done. Avoid linking promotional "our guide" phrasing.

## 7. Blockers and open items (Gates 1, 4, 5, 8)

1. **ChatSKU symptom capability is unproven.** Need from the user or ChatSKU team: either (a) a dated demo test with real symptom queries on a real catalog and the actual outputs, including failures, or (b) approval to publish the page as "what symptom search needs and how to test for it" without claiming ChatSKU does it. Option (b) is safe and still unique. Without one of these the page is NOT READY FOR PUBLICATION as framed in the task.
2. No independent B2B/industrial research on symptom search. Page must say so.
3. Pump example cause list needs an engineering source or must stay generic and labelled hypothetical.
4. Re-fetch the UNVERIFIED vendor pages (MSC, Parker, Verusen, manufacturingleadgeneration, Scube) before any is cited.
5. Check https://chatsku.com/why-b2b-customers-still-call/ for overlap.
6. Brand note: `brand.md` bans the bare word "chatbot" and "AI-powered" filler; keep to "AI catalog assistant" and describe the actual mechanism.
7. Brand.md says do not name competitors. Parts Town is not a ChatSKU competitor (it's a parts distributor), so naming it as an example is fine.
