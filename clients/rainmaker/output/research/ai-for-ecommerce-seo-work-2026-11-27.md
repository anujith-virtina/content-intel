---
title: Research notes, how eCommerce businesses use AI for SEO work without losing rankings
client: rainmaker
date: 2026-11-27
topic: Using AI tools to do eCommerce SEO work (workflow guide), risks, Google policy, human review, measurement
audience: Owners and marketing leads at eCommerce brands (B2C and B2B), US, know SEO basics and have Search Console
stage: research
slug: ai-for-ecommerce-seo-work
---

## 0. Pre-flight

Files read first: master manual, conversational voice, blog standard, rainmaker MUST-FOLLOW-RULES, all five style files, post 2132 gold-standard HTML.

Checked as of 2026-11-27. Some pages I fetched show no "last updated" date (flagged per source). Where Google pages carry no visible date, the creator must write "checked 2026-11-27", not invent a date.

### Keyword inputs (source: Google Search Console via onsite.so, rainmaker.uno, 28 days to 2026-11-25; supplied by the orchestrator, not re-verified by me; no volumes invented)

| Keyword | Impressions (28d) | Role |
|---|---|---|
| how do ecommerce businesses use ai for seo | 8 | primary (question form) |
| ai-powered seo content creation for ecommerce | 10 | secondary |
| ai seo strategy for ecommerce brands | 4 | secondary |
| how do i do ai seo for ecommerce | 3 | secondary |
| ai seo for ecommerce | 42 | secondary, highest impressions |
| what is ai seo for e-commerce | 5 | secondary |
| ai seo for ecommerce websites | 4 | secondary |

Intent read (inference): informational and how-to. Two sub-intents sit in the same query set: (a) "what is AI SEO for ecommerce" (definition) and (b) "how do I do it" (workflow). The "ai seo" phrasing is also used for optimizing for AI answers (GEO). This post must define the term narrowly in the first lines and send the other meaning to post 2132. Impressions are very small, so this is a long-tail gain, not a volume play.

### Uniqueness check against the live Rainmaker inventory (wp/v2/posts fetched 2026-11-27, 38 posts)

No existing post covers this topic. Closest posts and what to avoid:

| Post | URL | What it covers | What this post must NOT repeat |
|---|---|---|---|
| 2132 (2026-11-18) | https://rainmaker.uno/what-118000-chatgpt-prompts-mean-for-your-seo-strategy/ | SparkToro prompt study, AI citations, schema, Merchant Center feed sync, product-page answers | Anything about being cited in ChatGPT, AI Overviews, AI Mode. Link only. |
| 1939 (2024-10-29) | https://rainmaker.uno/how-ai-is-redefining-ecommerce-seo/ | Verified headings: "SEO Keyword Research AI" and "Content Optimization AI" (high level), 7 in-store applications (price optimization, predictive analytics, image/voice search, recommendations, chatbots, "Compelling Content", fraud). No human-review or risk section. Does not mention alt text or schema. | In-store AI features. Generic "AI helps" statements. |
| 2106 (2024-12-04) | https://rainmaker.uno/comprehensive-guide-for-ecommerce-keyword-research/ | Verified headings: search intent, Autosuggest, PAA, competitor analysis, tool list (Semrush, Ahrefs, Google Trends, Keywords Everywhere, GSC). No AI, no clustering. | Keyword research basics. Only the AI clustering step is new. |
| 2026 (2024-09-12) | https://rainmaker.uno/generative-engine-optimization/ | What GEO is, how to optimize to be surfaced by AI platforms. Gives no guidance on using AI to produce content. | GEO definitions. |
| 1977 (2024-09-02) | https://rainmaker.uno/google-tips-for-product-rich-results/ | Product rich results tips (not fetched; title only) | Do not duplicate product schema how-to. Keep schema section to "AI-generated markup must match the page". |
| 1372 (2022-10-06) | https://rainmaker.uno/google-helpful-content-update/ | Helpful content review guide (not fetched; title only) | Optional link for helpful-content background. Creator should fetch headings first. |
| 1679 (2023-01-27) | https://rainmaker.uno/shopify-image-seo/ | Shopify image SEO (not fetched; title only) | Alt text basics. Our alt-text section is about AI generation plus review. |

Service pages (fetched, content loads; HTTP status code not directly observable through my fetch tool, so the publisher must curl-check 200):
- https://rainmaker.uno/ecommerce-seo/ (title "eCommerce SEO Agency | eCommerce SEO Services")
- https://rainmaker.uno/ecommerce-product-page-optimization/ (title "eCommerce Product Page Optimization | Rainmaker.UNO")
- Not checked by me: /pricing/, /contact/, /search-engine-optimization/, /page-speed-optimization/.
- /ecommerce-seo-expert-tips returned 404. Do not use that URL. The real post is /seo-tips-to-increase-organic-traffic/ (2072), not fetched.

Competitor scan (2 fetched, both vendor/agency pages):
- Propulse Agency, "AI generated content SEO risk ecommerce", undated (inferred mid-2026): thin/duplicate framing, detection unreliable, editorial review. Zero statistics, no named Google policy. https://propulse-agency.com/blog/ai-generated-content-seo-risk-ecommerce/
- Debutify, "Ecommerce AI SEO", 2025-06-19: tool list and generic playbook, unsourced claims (80% time savings, 20% revenue lift), no hallucination risk discussion, promotes own theme. https://debutify.com/blog/ecommerce-ai-seo
- Other results on page one of a broad search (seen as titles only, not read): Typeface, Shopaccino, Mak Digital, Ecommerce Paradise, seospace.

## 1. Gap (the angle)

Competitors say "use AI, edit it." None I read:
1. Name Google's exact policies and what they actually say (spam policy scaled content abuse; the gen-AI content page; Merchant Center's separate labeling rule for AI titles and descriptions).
2. Give a task-by-task workflow with an input, an AI job, a human check, and a failure mode for each task.
3. Admit the evidence limits (the AI-and-rankings studies are correlational and use the vendor's own detector).
4. Give a concrete rollout and measurement design (pilot a slice of the catalog, holdout, GSC page-group comparison).

Recommended thesis: AI is good at the repetitive, structured, checkable work in eCommerce SEO (extracting attributes, clustering, drafting first versions, finding gaps). It is bad at facts it does not have. Rankings are lost when AI is used to publish many pages with nothing new on them, or to invent specs. So: give AI data to work from, give a person the sign-off, ship in small batches, and measure against a control group.

Distinct from 2132 (citations) and 1939 (in-store AI, high level).

## 2. Sub-questions the post should answer (outline from user questions; no fixed template)

1. What does "AI SEO for ecommerce" mean in this post? (Define narrowly: using AI to do SEO tasks. Point to 2132 for being cited in AI answers.)
2. Is AI content allowed? What does Google actually say? (Yes, with conditions; spam policy; fact check; disclosure suggestion.)
3. Which SEO jobs is AI good for, and which does it break? (Task table.)
4. How do you write product and category descriptions with AI without thin or duplicate pages? (Inputs, one-attribute-per-page uniqueness, variants/canonical.)
5. How do you use AI for keyword clustering, internal links, schema, alt text, FAQs from tickets and reviews, content audits? (Step per task, with verify step.)
6. What goes wrong? (Invented specs, duplicate near-copies, wrong schema, scaled pages, claims that conflict with Merchant Center feed.)
7. What does a human-review workflow look like? (Pilot, spec check against source of truth, editor checklist, sampling, rollout gates.)
8. How do you know it helped? (GSC page groups, holdout, indexing, conversion, time window, seasonality. Do not promise timelines.)

Suggested format (analyzer decides): house layout from 2132 (hero, Short answer, Key takeaways, question H2s, at least one table, checklist, "Where should you start?", FAQ with JSON-LD). Article type is a how-to plus risk guide, so include prerequisites, steps, validation per the manual section 4.

## 3. Verified source notes

### A. Google Search Central: Google Search and AI-generated content (blog)
- URL: https://developers.google.com/search/blog/2023/02/google-search-and-ai-content
- Date: 2023-02-08 (fetched and confirmed).
- Content: Google does not ban AI content; quality, not production method, is the test. Using automation, including AI, primarily to manipulate rankings violates spam policies. Not all automation is spam (sports scores, weather given as examples). Evaluate content against E-E-A-T and "made primarily for people."

### B. Google Search Central: Using generative AI content on your website
- URL: https://developers.google.com/search/docs/fundamentals/using-gen-ai-content
- Date: no visible updated date on the fetched text. A secondary LinkedIn post reportedly says the page was changed 2026-10-01 to add a fact-checking line. [unverified]; I could not confirm it. The fetched text I read already contains the fact-check line (below), so the point stands regardless of when it was added.
- Content (paraphrased): gen AI can help with research and adding structure to original content. Models predict likely text, so they can produce inaccuracies; Google says it is critical to manually fact-check AI output before publishing. Using AI tools to create many pages without adding user value may violate the scaled content abuse policy. Consider telling readers how content was created. AI-generated titles, meta descriptions, structured data and image alt text need the same accuracy review because they can show in Search. Structured data must follow general guidelines and be validated. For ecommerce, Merchant Center has its own labeling requirement for AI-generated product data and images (see D).
- Note: Google points to Search Quality Rater Guidelines sections 4.6.5 and 4.6.6 for scaled content abuse and low-effort content, and says rater scores do not directly influence ranking.

### C. Google spam policies, scaled content abuse
- URL: https://developers.google.com/search/docs/essentials/spam-policies
- Date: no visible updated date in fetched text. Cite as "checked 2026-11-27".
- Content: scaled content abuse is many pages generated mainly to manipulate rankings and not help users, typically large amounts of unoriginal content. Examples include using generative AI or similar tools to produce many pages without adding user value, scraping feeds and search results, and automated transformations like synonymizing or translating that add little value. Keyword-stuffed pages that make little sense also listed. Google recommends excluding such content from Search if you host it.
- Not stated on that page (do not claim): any rule specific to product descriptions, or any numeric threshold of "too many pages."

### D. Google Search Central blog: March 2024 core update and new spam policies
- URL: https://developers.google.com/search/blog/2024/03/core-update-spam-policies
- Date: 2024-03-05 (confirmed).
- Content: scaled content abuse applies whether content is produced through automation, human effort or a combination. Not a ban on automation. Also introduced expired domain abuse and site reputation abuse (not relevant to this post).

### E. Google Search Central: Creating helpful, reliable, people-first content
- URL: https://developers.google.com/search/docs/fundamentals/creating-helpful-content
- Date: no visible updated date.
- Content: generating large amounts of text with AI "without manual oversight or curation" is low effort. Who/How/Why framing: clear authorship, explain how content was produced including automation or AI, and make it primarily for people. E-E-A-T is not itself a ranking factor, trust is the most important element. Warns against changing dates to look fresh when content has not substantially changed (useful for the measurement/refresh section).

### F. Google Merchant Center Help: AI-generated content
- URL: https://support.google.com/merchants/answer/14743464
- Date: no visible date (footer "2026 Google" only).
- Content: AI-generated titles must go in `structured_title` and AI-generated descriptions in `structured_description`, each with `digital_source_type` = `trained_algorithmic_media` plus a `content` sub-attribute. Images made with gen AI must carry IPTC DigitalSourceType metadata (TrainedAlgorithmicMedia, CompositeSynthetic or AlgorithmicMedia). A search snippet from a regional page also says that if both structured and plain versions are submitted, only the plain one is used. I did not see that line on the page I fetched, so treat it as [unverified] and have the creator re-read the live page before stating it.
- Scope: this is a feed rule for Google Merchant Center. It is not an on-page requirement. Do not say it is a ranking rule.
- Tie to 2132: 2132 already says keep feed and page in agreement. This post only covers the labeling rule and links to 2132 for feed hygiene.

### G. Google Search Central: Product structured data
- URL: https://developers.google.com/search/docs/appearance/structured-data/product
- Date: no visible date.
- Content: two classes of product result, product snippets (pages where people can't directly buy) and merchant listings (pages where they can). Variant markup helps Google identify variations of a parent product. Pairing markup with a Merchant Center feed helps verify the data.
- Required/recommended property lists are on linked pages, not on this page. Creator must not list properties from memory.

### H. Google Search Central: structured data policies
- URL: https://developers.google.com/search/docs/appearance/structured-data/sd-policies
- Date: no visible date.
- Content: do not mark up content that is not visible to readers; do not use misleading markup such as fake reviews; if a page shows several reviews, markup should reflect them. Structured data issues can lead to a manual action that removes rich result eligibility. Google states this manual action does not affect the page's ranking in web search.
- Use: an AI that writes JSON-LD for a field the page does not show (rating, material, warranty) breaks this rule.

### I. Google Search Central: Image SEO best practices (alt text)
- URL: https://developers.google.com/search/docs/appearance/google-images
- Date: no visible date.
- Content: alt text should be useful, information-rich, describe the image in page context. Do not stuff keywords. Example in the doc contrasts "puppy" with "Dalmatian puppy playing fetch".

### J. Google Search Central: consolidate duplicate URLs
- URL: https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls
- Date: no visible date.
- Content: duplicate or very similar pages are handled by choosing a canonical (redirects strongest, then rel=canonical, then sitemap). Google picks one itself if you do not. Page does not discuss penalties.
- Use: near-identical AI descriptions across variants is a canonicalization and crawl issue, not a "penalty." Do not say Google penalizes duplicates. The Mueller "no penalty for duplicate product descriptions" comment I saw is a secondary report on a Search Engine Journal page with no date; [unverified], do not use.

### K. Study: Ahrefs, AI content in Google's top results (2025)
- URL: https://ahrefs.com/blog/ai-generated-content-does-not-hurt-your-google-rankings/
- Publisher/date: Ahrefs, 2025-07-07.
- Scope: about 600,000 pages, top 20 results for 100,000 random keywords, classified with Ahrefs' own AI detector. Results: 4.6% pure AI, 13.5% pure human, 81.9% mixed. Correlation of AI share and ranking position 0.011. Ahrefs itself says no detector is perfect and false positives happen.
- Not eCommerce-specific. Correlational. Vendor-run (Ahrefs sells the detector). Not evidence of what AI did to a given store.

### L. Study: Ahrefs follow-up, AI scores in top 10 and indexing (2026)
- Publisher/date: Ahrefs published 2026-07-27, reported by Search Engine Journal (Matt G. Southern) 2026-07-28. URL for the reporting: https://www.searchenginejournal.com/heavily-ai-flagged-pages-still-rank-across-googles-top-10/583983 . I did not fetch Ahrefs' own post; the Ahrefs URL appearing in search was https://ahrefs.com/blog/google-doesnt-punish-ai-content/ (the title in results: "Google Doesn't Punish AI Content; It Punishes Bad Content (331k Pages Studied)"). Creator should fetch the Ahrefs post itself before citing figures.
- Scope per SEJ: about 150,000 top-10 pages (each 350+ words) from 100,000 searches in June 2026, plus a separate roughly 100,000-page index check. Findings: 54.7% of top-three pages under 20% AI score; pages scoring under 50% held 82.2% of top-three spots; pages at 100% were 5.3% of top-three pages; average AI score 27.1% at position 1 vs 30.9% at position 10; share of pages with signs of being indexed fell as AI score rose (49.28% under 20%, down to 40.35% at 80%+).
- Caveats Ahrefs/SEJ state: own detector, scores estimate how much reads as AI, not who wrote it; index figures are proxies; correlational; study did not assess depth, originality or accuracy; 2025 and 2026 samples differ and do not compare cleanly.
- Conflict to flag: the 2025 study found about zero correlation; the 2026 study shows a modest link between higher AI score and lower position and lower indexing signals. Present both, dated, and say the evidence is mixed and correlational.

### M. Study: Fang, Yuan, Zhang, Donati, Sarvary, "Generative AI and Sales Productivity: Field Experiments in Online Retail"
- URL: https://arxiv.org/abs/2510.12049
- Date: first submitted 2025-10-14; last revised 2026-06-29 (v6). Preprint, not peer reviewed as far as the page shows.
- Scope: randomized field experiments on a "leading cross-border online retail platform" (unnamed), run 2023-2024, seven GenAI workflows (customer service, product matching, advertising, seller services). Sales effects ranged from no detectable impact to 16.3% depending on workflow; gains came mainly from higher conversion; returns and ratings did not worsen.
- Does NOT measure SEO or organic rankings. Do not use it as evidence for AI descriptions and rankings. Safest use: skip it, or one cautious sentence that the best experimental evidence is about conversion on one marketplace, not organic search.
- Warning: a search-tool summary attributed to this paper specific figures (orders +1.1%, conversion +1.3%, +6.5% for short descriptions). The abstract I fetched does not show those numbers, and versions differ. Do not use those figures.

### N. Evidence not found (state plainly in the post)
- No controlled, dated, named-publisher study that measures organic ranking or traffic effects of AI-written product descriptions in eCommerce. Anecdotes exist (a vendor blog claimed average position 18 to 6, a fashion brand claimed +31% conversion) but I did not open them and they have no method. Do not use them.
- No Google statement that targets ecommerce product descriptions specifically within the scaled content abuse policy.
- No verified Rainmaker client case on AI-assisted descriptions. Brand rules allow only the published travel-firm case study, which is not about this. Any example must be labelled hypothetical.

### O. Vendor capabilities (only from the vendor's own page; verified)
- Shopify Help Center, "Tips for using Shopify Magic" (https://help.shopify.com/en/manual/ai-powered-tools/shopify-magic/tips), no visible date. Says review everything generated before approving, tools can make mistakes, same request may not give the same result, ask for a before-and-after preview when changing several fields, and the user is responsible for what they accept. I also saw via search that Shopify Magic can generate product descriptions in the product editor (help.shopify.com/docs/marketplaces/product-description/add-shop-policies title "Automatically generating product descriptions"; app listing https://apps.shopify.com/built-in-features/magic-product-descriptions). I did not open the description page itself, so only use the review and accuracy statements above, and have the creator fetch the description page before stating feature details (languages, plan availability, tone options came from a search summary).
- Screaming Frog SEO Spider AI prompts: the official tutorial URL (https://www.screamingfrog.co.uk/seo-spider/tutorials/how-to-crawl-with-ai-prompts) returned 403 to my fetch tool. The search snippet says it connects to OpenAI, Gemini, Anthropic and Ollama, runs custom prompts on crawl data (up to 100 prompts, Config > API Access > AI), and v22.0 added embeddings with a 0.95 default semantic-similarity threshold. These come from a search-tool summary, not a page I read. [unverified]. Creator should re-fetch https://www.screamingfrog.co.uk/seo-spider-22/ and /seo-spider/semantic-similarity/ before naming features, or describe the task without naming the tool.
- Do not claim any tool "ranks" anything. No vendor page I read promises rankings.

## 4. Task-by-task workflow (the original contribution; this is Rainmaker's reasoning, not a sourced finding)

Label this section as Rainmaker's workflow recommendation. Each row needs an input, what AI does, the human check, and the failure mode. Failure modes marked "Google doc" tie to a source above.

| Task | Give the AI | Human check | Failure mode |
|---|---|---|---|
| Product description drafts | Verified spec sheet or PIM export, brand voice notes, 2 to 3 real customer questions | Every spec against supplier data; unique opening for top sellers; remove claims not in the data | Invented specs (hallucination, source B). Near-identical copy across variants (J). Scaled pages with no new value (C). |
| Category page copy | Top products, buying criteria from support or reviews, intent from GSC queries | Does it help choose? Matches what is on the page? | Generic filler above the product grid. |
| Attribute and spec extraction | Messy supplier text or PDFs | Spot-check a sample against source documents; check units | Wrong unit or swapped value flows into feed and schema. Merchant Center labeling for AI-generated title/description (F). |
| Keyword clustering | GSC query export, product names | Check that each cluster maps to one intent and one page; check against live SERP | Merging queries with different intent; cannibalization. Link 2106 for basics. |
| Schema and JSON-LD | Visible page fields only | Validate; compare each marked-up value to what the page shows | Markup for content not visible (H). |
| Alt text | Product name, attribute, image | Describe what the photo shows (I) | Keyword-stuffed or wrong product. |
| Meta titles and descriptions | Page copy and target phrase | Title length, accuracy, uniqueness | They can show in Search, so they need the same accuracy review (B). |
| Internal-link suggestions | Crawl export, page list | Each suggestion relevant to the reader; anchors 2 to 5 words | Over-linking, links to out-of-stock or redirecting URLs. |
| FAQs from tickets and reviews | Exported tickets or reviews (remove personal data first) | Answer from policy or product data, not from the model's memory | Invented policy (returns, warranty). |
| Content audit | Crawl plus GSC export | Prioritize by clicks lost or conversions, not by AI score | Mistaking a detector score for quality (K, L both say a score is not proof). |

Privacy point to include in one line: strip names, emails and order numbers before pasting tickets or reviews into any AI tool. (Rainmaker advice; I have no source for a legal rule, so do not cite law.)

### Human-review workflow (proposed structure for the end of the post)
1. Pick a pilot slice (for example one category) and keep a comparable slice untouched as a holdout.
2. Build the source-of-truth sheet before prompting (specs, policies, sizes, materials).
3. Generate in small batches, never the whole catalog.
4. Editor checklist: facts match the sheet, no claim without data, something specific to this product, no near-duplicate of a sibling page, tone consistent, markup matches visible text.
5. Sample review rule: review 100% of top-revenue pages and a fixed sample of the rest. State this as a suggestion, not a standard. Do not invent a "10% sample rule" and call it industry practice.
6. Ship, then watch indexing and impressions before rolling out further. Stop if "Crawled, currently not indexed" or "Duplicate, Google chose different canonical" counts climb for the pilot URLs (Search Console statuses; the creator should confirm the exact wording in the live Page indexing report).
7. Record who reviewed what and how AI was used, per Google's who/how/why guidance (E).

### Measurement (verify against the master manual section 19)
- Compare pilot vs holdout in Search Console by page group: clicks, impressions, average position, indexed counts, and the Page indexing report.
- Add GA4 or store data: organic conversion rate and revenue for the same URLs. (Rainmaker house bounce limit is not needed here.)
- Use at least a full buying cycle and account for seasonality; do not state a timeline for results.
- Avoid changing titles, schema and copy at once on the same pages if you want to know what worked, or accept you will not know.
- Don't claim causation from before-and-after alone.

## 5. Claim-to-source register

| # | Claim | Source URL | Source date | Confidence | Caveat |
|---|---|---|---|---|---|
| 1 | Google does not ban AI-generated content; it judges quality | https://developers.google.com/search/blog/2023/02/google-search-and-ai-content | 2023-02-08 | High | Superseded in detail by the current docs (B, C) |
| 2 | Using automation or AI mainly to manipulate rankings violates spam policy | same as 1 | 2023-02-08 | High | |
| 3 | Scaled content abuse applies whether made by automation, humans or both | https://developers.google.com/search/blog/2024/03/core-update-spam-policies | 2024-03-05 | High | |
| 4 | Using gen AI to produce many pages without adding user value may violate scaled content abuse | https://developers.google.com/search/docs/essentials/spam-policies and https://developers.google.com/search/docs/fundamentals/using-gen-ai-content | undated pages, checked 2026-11-27 | High | |
| 5 | Google says it is critical to manually fact-check AI output; models can hallucinate | using-gen-ai-content (above) | undated, checked 2026-11-27 | High | A secondary post says this was added 2026-10-01 [unverified] |
| 6 | AI-generated meta descriptions, titles, structured data and alt text need accuracy review | using-gen-ai-content | undated | High | |
| 7 | Google suggests telling readers how automation was used | using-gen-ai-content; creating-helpful-content | undated | High | It is a "consider", not a rule |
| 8 | Large amounts of AI text "without manual oversight or curation" is low effort | https://developers.google.com/search/docs/fundamentals/creating-helpful-content | undated | High | |
| 9 | Merchant Center requires AI-generated titles and descriptions in structured_title / structured_description with trained_algorithmic_media, and IPTC metadata on AI images | https://support.google.com/merchants/answer/14743464 | undated | High for the labeling rule | Feed rule only. Re-read live page. "Plain version wins if both sent" line is [unverified] |
| 10 | Markup must not describe content not visible on the page; violations can cause a manual action that removes rich results, not a ranking drop in web search | https://developers.google.com/search/docs/appearance/structured-data/sd-policies | undated | High | |
| 11 | Product markup has two result types (snippets and merchant listings), supports variants | https://developers.google.com/search/docs/appearance/structured-data/product | undated | High | Property lists are on linked pages |
| 12 | Alt text should be specific, not keyword-stuffed | https://developers.google.com/search/docs/appearance/google-images | undated | High | |
| 13 | Duplicate/very similar pages are handled by canonical selection | https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls | undated | High | Page does not mention penalties either way |
| 14 | In a 2025 Ahrefs sample (about 600,000 pages), 86.5% of top-20 pages contained some AI content (100% minus 13.5% pure human); correlation of AI share with position was 0.011 | https://ahrefs.com/blog/ai-generated-content-does-not-hurt-your-google-rankings/ | 2025-07-07 | Medium | Ahrefs detector, correlational, not eCommerce-specific. 86.5% is arithmetic from 13.5% pure human, which a search summary also stated |
| 15 | Ahrefs 2026 follow-up: higher AI scores sat slightly lower in top 10 and showed fewer signs of indexing | https://www.searchenginejournal.com/heavily-ai-flagged-pages-still-rank-across-googles-top-10/583983 (reporting Ahrefs 2026-07-27) | 2026-07-28 | Medium | Secondary report. Fetch Ahrefs original before citing figures |
| 16 | Randomized experiments on one marketplace showed GenAI workflows raised sales up to 16.3% for some workflows, mainly via conversion | https://arxiv.org/abs/2510.12049 | v1 2025-10-14, v6 2026-06-29 | Medium-low for this post | Not about SEO, preprint, platform unnamed. Probably leave out |
| 17 | Shopify tells merchants to review AI output before approving and that results vary run to run | https://help.shopify.com/en/manual/ai-powered-tools/shopify-magic/tips | undated | High | Only that; feature details unverified |
| 18 | No controlled public study found on AI product descriptions and organic rankings | (absence; searches run 2026-11-27) | n/a | Medium | Say "I did not find", not "none exists" |

Claims NOT to make: any percentage lift from AI descriptions; "Google penalizes AI content"; "Google never penalizes duplicate descriptions"; "AI detectors prove quality"; any ranking or timeline promise; any Rainmaker client result.

## 6. People Also Ask-style questions

I could not read the live PAA box: a fetch of the Google results page returned only a "trouble accessing Google Search" shell. All five below are INFERRED from the keyword set and standard question patterns, not observed. The analyzer or user should verify them in a browser before the creator labels any as "seen in PAA".

1. Can you use AI for ecommerce SEO? (inferred from primary keyword)
2. Will Google penalize AI-generated product descriptions? (inferred, high intent, matches the spam policy question)
3. How do I write product descriptions with AI without duplicate content? (inferred from "ai-powered seo content creation for ecommerce")
4. What is AI SEO for ecommerce? (matches the GSC query "what is ai seo for e-commerce", observed in GSC, not PAA)
5. What are the best AI tools for ecommerce SEO? (inferred; careful, a tool list needs verified vendor pages. Recommend answering by task, not by ranking tools)
6. How do I check whether AI content hurt my rankings? (inferred, ties to measurement section)

## 7. Suggested internal links (anchor | URL | purpose); all from the live inventory; publisher must verify 200 with curl

| Anchor (2 to 5 words) | URL | Purpose |
|---|---|---|
| AI citation research | https://rainmaker.uno/what-118000-chatgpt-prompts-mean-for-your-seo-strategy/ | Send "get cited in ChatGPT/AI Overviews" intent to 2132 |
| eCommerce keyword research | https://rainmaker.uno/comprehensive-guide-for-ecommerce-keyword-research/ | Basics before the clustering step |
| generative engine optimization | https://rainmaker.uno/generative-engine-optimization/ | Define GEO in one clause, then link |
| AI in eCommerce SEO | https://rainmaker.uno/how-ai-is-redefining-ecommerce-seo/ | In-store AI features (pricing, recommendations, fraud) |
| product page optimization | https://rainmaker.uno/ecommerce-product-page-optimization/ | Soft service pointer near descriptions |
| eCommerce SEO services | https://rainmaker.uno/ecommerce-seo/ | One soft line at the end |
| Helpful content review | https://rainmaker.uno/google-helpful-content-update/ | Optional, 2022 post; check it is not out of date before linking |

Rules: 3 to 6 links, no "our guide" anchors, no promotional interlinks (house rules).

## 8. Facts to watch and conflicts between sources

- Ahrefs 2025 (correlation about zero) vs Ahrefs 2026 (higher AI score slightly lower and less indexed). Different samples. Present as mixed, correlational.
- Google says AI content is allowed, yet also says it may violate scaled content abuse when it adds no value. Not a contradiction: the test is value, not tooling.
- A search summary quoted specific lift figures for the arXiv paper that the abstract does not contain. Excluded.
- Screaming Frog embeddings: search summary says Gemini embeddings are in the official tutorial while older posts describe OpenAI embeddings. Unresolved because the official page was blocked for me. Avoid naming a provider or re-verify.
- The Merchant Center "plain wins if both are sent" line appeared in a search summary only.

## 9. Voice and format reminders for the analyzer and creator

- Open with `<p><strong>Short answer:</strong> ...</p>` (house pattern, post 2132). Short answer is roughly: yes, use AI for drafting, extraction, clustering and checking; no, do not publish unreviewed pages or let it supply facts; Google's test is whether pages add value, so review and measure on a pilot.
- No em dashes, no exclamation marks, no AI-tell words, sentences mostly under 20 words. At most one soft service line.
- Hypotheticals labelled "Example (hypothetical)". A good one: a store with 3,000 SKUs and a supplier spec sheet, showing a bad AI output (invented "waterproof" claim) caught by the spec check. It must be clearly invented.
- No fake case results. Do not imply Rainmaker has run AI description tests unless the user supplies data. [INTERNAL EVIDENCE NEEDED: any approved Rainmaker experience with AI-assisted catalog work.]
- Author: site's existing author, user 1, no fake byline. Draft only.
- Meta: Yoast title at most 60 characters, no brand suffix; description 150 to 160 characters containing the focus keyphrase. Focus keyphrase suggestion: "ai seo for ecommerce" (42 impressions, highest in the set). Analyzer to confirm. The primary-question keyword "how do ecommerce businesses use ai for seo" belongs in an H2 and the first 100 words.
- Schema: Article, FAQPage mirroring the visible FAQ, BreadcrumbList. FAQ answers must be additional questions only (manual section 6).

## 10. Open items and blockers for the next stage

1. PAA questions are inferred, not observed.
2. No Rainmaker first-party case on this topic. Use hypothetical or omit.
3. Ahrefs 2026 original page not fetched; fetch before citing numbers.
4. Screaming Frog and Shopify description-page feature details unverified; verify or generalize.
5. Merchant Center "both attributes" behavior unverified; re-read live page.
6. Google pages have no visible dates; cite as checked 2026-11-27.
7. Internal link HTTP status codes must be curl-checked by the publisher; my tool could not report status codes.
8. Posts 1977, 1372, 1679, 2072 were only seen as titles; fetch headings before linking.
9. Human editorial approval required before publish (manual section 17).
