---
title: Why do B2B customers still phone and email instead of ordering or asking online? (research notes)
client: chatsku
date: 2026-11-26
topic: Why B2B customers fall back to phone/email, and what each call tells a sales or ecommerce lead
audience: Sales managers, ecommerce managers and owners at B2B manufacturers, distributors, wholesalers ($1M-$50M)
stage: research
slug: why-b2b-customers-still-call
---

# Research notes: why B2B customers still call instead of using the website

Master manual v1.1 and conversational-voice rule applied. Checked 2026-11-26. Nothing below is invented; items I could not verify are tagged [unverified] or listed under Gaps.

## 0. Uniqueness check

Source list: `_live-titles-2026-11-26.txt` (64 posts, newest 4493). Plus REST searches on chatsku.com for: datasheet, certification, substitute, compliance, spec, Gartner, pilot, self-service, McKinsey, reorder, login, returns, onboarding, phone, calls, online ordering. No post owns the chosen angle.

Nearest posts and why the angle is still new:

| Post | What it owns | How this post differs |
|---|---|---|
| 369 b2b-customers-leave-for-faster-competitors | Buyers switch for faster answers (Sana 2025 switching stats, response time) | This post is about buyers who stay but fall back to phone/email, and WHICH missing answer sends them there |
| 4493 buyer-chat-questions-catalog-gaps | Weekly routine tagging CHAT questions to fix catalog gaps | This post is about the phone/email channel and a keep / move / fix decision per call type. No weekly tagging routine. Do not repeat its tagging method |
| 4015 inquiry-tracking-seven-day-count | 7-day count of unlogged inquiries per door, "unlogged inquiry rate" | Counting and CRM logging. This post does not count or compute a rate. Do not reuse the coined term |
| 3956 ai-sales-agent-vs-chatbot-vs-sales-rep | Tool-type choice; which questions go to rep vs AI | Buyer-side diagnosis (why they call), not vendor-type choice. Link to 3956 for the routing question, do not redo it |
| 380 b2b-conversational-commerce | Already cites Gartner 67% rep-free, 17% time with reps, McKinsey self-serve | Do not make "buyers prefer rep-free" the thesis. Use it only as context |
| 266 / 186 / 299 / 3010 | conversion rate, after-hours, post-quote silence, reps vs AI | Not overlapping in thesis |

Residual risk: moderate overlap in audience pain with 369 and 3956. The analyzer should keep the thesis on "the call is a symptom of a specific missing answer" and the keep/move/fix split.

## 1. Candidates considered (as questions a lead would type)

1. CHOSEN: "Why do my B2B customers still call and email orders instead of using our website, and what do I do about it?"
2. "How do I pilot an AI catalog assistant for 30 days and what do I measure?" Rejected. Thin independent evidence, overlaps 3305 (six in-demo tests), 4493 (weekly review) and draft 3294 (KPIs). Mostly opinion, no verified outcomes to cite.
3. "Where do buyers find datasheets, SDS and certifications, and can a chatbot answer for them?" Rejected. Genuinely open lane (no live post), but ChatSKU's own pages (/faq/, /pdf-catalog-chatbot/, /features/) do not state it ingests datasheets, SDS or certificates, nor that answers cite source documents. Cannot claim product mechanics. Revisit if the user confirms the feature.
Also dismissed: rep-free buying preference (covered in 380), wrong-part returns (evidence is auto-aftermarket and vendor-sourced), cost per manual order (every figure is vendor-sourced, see Gaps), reorder portals (reorder is not a verified ChatSKU mechanic).

## 2. Why chosen

- Real question, real search language ("why do customers still call instead of ordering online").
- Strongest independent evidence set of the three: Sana buyer surveys (barriers to ordering online), Gartner (2026), Channel Marketing Group/BigCommerce (2025), Distribution Strategy Group, McKinsey (rule of thirds).
- A clean four-part spine falls out of the data: the top barriers buyers name are delivery time, price, stock and product information. Calls cluster around the same four, so the post can sort calls into "keep as a call", "move online", "fix the data".
- ChatSKU is relevant without a pitch: it answers product/spec questions, applies customer groups and tiered pricing, and starts quotes, from the catalog (verified on /ai-sales-assistant-b2b-ecommerce/ and /faq/). It is NOT the fix for stock accuracy or portal ordering, and the post should say so.

## 3. Thesis candidates for the analyzer

- Short answer: buyers rarely call because they like calling. They call because the website could not answer one of four things (price that applies to them, stock/lead time, whether it fits, an order too awkward to key in), or because the purchase is complex enough that they want a person. The call tells you which.
- Say who this is NOT for: companies with very few, relationship-driven accounts and no online catalog at all.
- Honest limit: the research on WHY buyers phone is thin. Surveys measure barriers and preferences, not call reasons. The post should say that and tell the reader to check their own call log.

## 4. Claim-to-source register

Confidence: H = fetched primary/near-primary text, M = fetched via credible secondary relaying the original, L = search summary only, re-verify before drafting.

| # | Claim (as supported) | Source URL | Source date | Checked | Exact wording / basis | Conf | Caveat |
|---|---|---|---|---|---|---|---|
| 1 | 69% of B2B buyers prefer to validate AI-generated insights with sales reps. Survey of 645 B2B buyers, Aug-Sep 2025. | https://finance.yahoo.com/sectors/technology/articles/gartner-survey-finds-69-b2b-130000774.html (Business Wire copy of Gartner release). Gartner original: https://www.gartner.com/en/newsroom/press-releases/2026-05-20-gartner-survey-finds-sixty-nine-percent-of-b-two-b-buyers-turn-to-sales-reps-to-validate-ai-generated-insights | 2026-05-20 | 2026-11-26 | "Sixty-nine percent of B2B buyers prefer to validate AI-generated insights with sales reps" | H (press-release text), Gartner URL returns 403 to fetch | Release does not describe sampling, geography or margin of error. A preference, not measured behavior |
| 2 | Buyers used an average of seven information sources in a recent purchase; 45% used GenAI, mainly for vendor and product information | same as #1 | 2026-05-20 | 2026-11-26 | "average of seven information sources"; "45% said they used GenAI" | H | same caveat |
| 3 | Reps remain the most important information source when buyers research a need, pick a preferred supplier and finalize the purchase | search summary of the Gartner release (demandgenreport.com coverage: https://www.demandgenreport.com/industry-news/news-brief/gartner-ai-is-reshaping-b2b-buying-but-human-sellers-still-close-the-confidence-gap/53046/) | 2026-05 | 2026-11-26 | paraphrase only | L | Not read in full. Re-verify wording before use or drop |
| 4 | 67% of B2B buyers prefer a rep-free experience (for at least part of the purchase). 646 buyers, Aug-Sep 2025. Early-stage rep engagement declining; reps expected later for complex deal support | https://www.digitalcommerce360.com/2026/03/17/gartner-b2b-buyers-rep-free-purchasing-ai-reshapes-sales/ and https://distributionstrategy.com/2026/03/most-b2b-buyers-prefer-rep-free-purchasing-as-ai-reshapes-sales/ | 2026-03-09 release, articles 03-17 and 03-18 | 2026-11-26 | "67% said they prefer a rep-free experience" | M | Relayed, Gartner page 403. Also note the 2025 release gave 61% (632 buyers, 2024 survey), different wave. Already used in post 380 |
| 5 | Roughly one buyer in three still does NOT prefer rep-free (implied by #4) | derived | | | arithmetic: 100 - 67 | M | Inference, label as such. "Part of the purchase" wording matters |
| 6 | Sana 2024 survey, 1,000 professional buyers (manufacturers, retailers, wholesalers, distributors) in US, UK, Mexico, Germany, Australia, Netherlands. Reasons holding buyers back from ordering online: 31% inaccurate delivery time info, 29% inaccurate pricing info, 28% inaccurate stock levels, 28% lack of product information | https://www.digitalcommerce360.com/2024/03/11/sana-commerce-survey-b2b-sellers-online-buyers-error-prone-order-processing/amp/ | 2024-03-11 | 2026-11-26 | list in article, figures as stated | M | Vendor-commissioned survey (Sana sells B2B ecommerce). Fieldwork dates not stated. Percentages are shares of respondents citing each reason, not shares of orders |
| 7 | Same survey: 79% prefer repeat orders online; 58% want complex, high-value transactions online; buyers hit errors on 33% of online orders; 68% discouraged from ordering online by order errors | same as #6 | 2024-03-11 | 2026-11-26 | as listed | M | same caveat. 33% is the survey's own figure (up from 28% in 2019) |
| 8 | Sana 2025 B2B Buyer Report (with Sapio Research), published Jan 29, 2025: 40% cite lack of transparency on stock and delivery dates as top frustration; 29% say inaccurate delivery times prevent ordering online; 28% hindered by inaccurate stock levels; 36% struggle to find products online; 64% expect agreed custom pricing accurate online; only 19% say online experience meets expectations | https://salestechstar.com/sales-engagement/new-survey-reveals-real-time-data-is-the-secret-weapon-for-winning-over-frustrated-b2b-buyers/ | 2025-01-29 | 2026-11-26 | e.g. "40% cite lack of transparency around stock and delivery dates as their top frustration" | M | Vendor-commissioned. Sample size not stated in this article. A search summary said 750 buyers, another outlet said 1,200 in another study. Resolve before quoting a sample size. Sana originals (sana-commerce.com) fail to fetch (header overflow) |
| 9 | Channel Marketing Group and BigCommerce report, 345 industrial-supply buyers/contractors: 65% made at least one online purchase in 2025 (45% in 2018); "when ecommerce tools fall short, they fall back on phone calls, texts, or in-person visits"; 58% of purchases outside traditional distributor relationships | https://www.digitalcommerce360.com/2025/06/09/industrial-b2b-buyers-digital-shift-order-online/ | 2025-06-09 | 2026-11-26 | quote under 15 words: "fall back on phone calls, texts, or in-person visits" | M | No fieldwork dates, no percentage for the fallback itself, BigCommerce is a platform vendor. Best direct support for "the call is a fallback" but qualitative |
| 10 | Distribution Strategy Group 2021 State of Shopping and Buying in Distribution, 6,000+ distributor customers: phone ordering "dropped the most of any of the 10 channels" vs prior study; search engines are the most frequent shopping location for manufacturing buyers (49%) | https://distributionstrategy.com/new-study-distributors-customers-prefer-manufacturers-websites-and-search-engines | 2021-07-27 | 2026-11-26 | as quoted | M | Five years old. Fieldwork date not stated. Use only as dated context, or skip |
| 11 | McKinsey B2B Pulse: buyers use about 10 channels (5 in 2016); "rule of thirds" split across in-person, remote, digital self-serve; with frequent transactions buyers lean self-serve, with large infrequent orders they prefer humans, even on reorders | https://www.mckinsey.com/capabilities/growth-marketing-and-sales/our-insights/five-fundamental-truths-how-b2b-winners-keep-growing (fetch timed out 3 times); channel count confirmed in https://www.digitalcommerce360.com/2024/03/27/mckinsey-b2b-buyers-digitally-enabled-sales-channels/ | 2024 | 2026-11-26 | DC360: "an average of five distinct channels... risen to 10" | channel count M; rule of thirds and frequency/size finding L | Rule of thirds and frequency-vs-size finding come from search summaries only. The McKinsey page must be opened and read by a human or on a retry before use. Sample size and countries not captured |
| 12 | McKinsey 2017 (Angevine, Plotkin, Stanley): 76% of buyers find it helpful to speak to a salesperson when researching a new product or service | https://www.mckinsey.com/business-functions/digital-mckinsey/our-insights/when-b2b-buyers-want-to-go-digital-and-when-they-dont | 2017 | 2026-11-26 | search excerpt | L | Not fetched, nine years old. Prefer to drop |
| 13 | Practitioner view: reps know perhaps 200 SKUs vs 50,000 in the catalog; online customers order more often and buy deeper into the catalog | https://b2becommerce.substack.com/p/no-your-ecommerce-isnt-cannibalizing | 2026-01-27 | 2026-11-26 | Rudy Abitbol, Substack | L as evidence | Figures are anonymized and secondhand. Do NOT quote numbers. At most cite as one practitioner's argument, or omit |
| 14 | Digital Commerce 360 sponsored playbook (Motivate): buyers revert to phone/email when bulk entry is tedious, one ordering method only, or price/availability/specs are wrong. Suggests PO/spreadsheet upload | https://www.digitalcommerce360.com/2024/12/16/the-distributor-ecommerce-playbook-give-buyers-the-tools-to-be-successful/ | 2024-12-16 | 2026-11-26 | paraphrase | L | Sponsored by a vendor; stats inside (Forrester 75%, Sana 90%, Gartner 80% forecast) have no dates. Use for the bulk-entry reason only if labeled as one vendor's argument |

### Claims to NOT use

- Baymard "48%" stat: fake per memory rule. Real Baymard figures are B2C.
- Post 380's "buyers spend 17% of purchasing time with vendor reps" attributed to McKinsey B2B Pulse. The 17% figure is widely attributed to Gartner, not McKinsey, and I could not fetch either primary source (Gartner 403). Treat as unverified. Do not repeat the attribution. Flag to the user that 380 may be misattributing it.
- "$30-$80 per manual order vs $1-$5 online" (attributed to an Institute of Financial Operations): every instance I found was vendor-sourced and the attribution could not be confirmed. Other per-order figures ($50-$150, $12 saving) are also vendor or vendor-commissioned. Do not use. This is a gap, not a finding.
- "ChatSKU handles 80% of routine inquiries" on /human-bottleneck/: vendor claim with no method. Do not use.
- McKinsey "20% to 67% of industrial companies prefer digital" in the DC360 summary: paraphrase of an unfetched source, wording may be off. Skip.
- Thomas Industrial Network 2004 "52% would move on if specific product info is unavailable": 20 years old. Skip or label as historic.
- Post 369's "response past five minutes cuts conversion 21x" and any 70%/60-70% rep-time figures: unsourced.
- Reorder-by-chat as a ChatSKU feature: not verified on ChatSKU pages.

## 5. Competing and complicating views

- Stated preference vs behavior: surveys say two-thirds or more prefer rep-free or online (Gartner 67%, Sana 73% prefer online), yet buyers still phone. Likely reasons given by the trade press: weak portal data, bulk entry, habit, rep incentives. Evidence that reps' commission worries slow adoption comes from a consultancy blog (reveation.io, scandiweb), anecdotal only.
- Gartner adds a twist for 2026: buyers use AI for research, then validate with reps (69%). So a call is not always a failure of the site. Some calls are confirmation, and should stay calls.
- Vendors in this space (Sana, BigCommerce, Motivate) all sell something that fixes the problem they describe. Say so in the post when citing them.

## 6. Competitor/ranking scan (angles and gaps)

Search results for the topic are dominated by: ecommerce vendor blogs (reveation.io "why B2B buyers call instead of ordering online", scandiweb, Shopify Enterprise "B2B ecommerce experience"), Digital Commerce 360 and MDM trade pieces. I read the DC360 playbook and the Substack piece in full; I saw other titles only in search results.
- Typical angle: "your portal is bad, here are portal features" (bulk upload, email-to-cart, real-time data).
- Gap: nobody sorts the call by REASON and decides which to keep. Nobody ties the call reasons to the four buyer-reported barriers. None addresses the AI-research-then-validate-with-a-rep behavior from Gartner 2026.
- Weakness in all of them: statistics from vendor surveys with no stated method.

## 7. Questions to shape the outline

Source note: I could not scrape live Google PAA or forum threads (no Reddit threads came back; web tools returned articles, not PAA boxes). The questions below are phrased from the themes in the articles above and should be treated as search-intent hypotheses, not verified PAA. Have the analyzer confirm 3-4 in Google before using as H2s.

Buyer/seller questions (hypothesized wording):
1. Why do my B2B customers still call and email orders instead of using the website?
2. How do I get B2B customers to order online?
3. Do B2B buyers actually want to talk to a sales rep?
4. What do B2B buyers ask before they place an order? (availability, price that applies to them, fit/compatibility, lead time)
5. Is it bad if customers keep calling?
6. Which calls should stay with the sales team and which should move online?
7. Will online ordering cannibalize my phone orders? (practitioner debate, see register #13)
8. What information is missing from my product pages? (28% product information in Sana 2024)
9. Can an AI catalog assistant answer pricing questions for customers with contract prices? (ChatSKU: customer groups and tiered pricing, per brand.md and /ai-sales-assistant-b2b-ecommerce/)
10. Do buyers who research with ChatGPT still call me? (Gartner 69%)

Real trade-press framings seen: reps shifting to "complex products, technical support, and strategic accounts" (DSG 2026-03-18); repeat orders sliding back to phone and manual entry (DC360).

## 8. Verified ChatSKU facts safe to use (checked 2026-11-26)

- /ai-sales-assistant-b2b-ecommerce/ (H1 "Your store has the cart. What it needs is an eCommerce sales assistant."): asks "2 or 3 clarifying questions" then suggests best-fit products; compares models with specs and price differences; applies customer groups, tiered and contract pricing per shopper; answers shipping and stock questions on product, category and cart pages; accepts natural language, voice and image queries.
- /demo/: live demo on a sample industrial-supplies catalog; includes quote request.
- /pdf-catalog-chatbot/ and /faq/: catalog from PDF, CSV, Excel, ERP export, or by connecting a backend; "Quote-ready RFQs land in your inbox while your team is offline"; email notification for every new quote.
- /faq/: no stated fallback for unanswered questions and no stated in-chat human handoff. Do NOT claim handoff, escalation, source citations, languages, or datasheet ingestion.
- Memory/brand rule: free trial excludes customer groups and tiered pricing (see /chatsku-pricing/ note in MUST-FOLLOW-RULES). Do not promise them in the trial. No "replaces your sales team". Never "chatbot" alone. No em dashes.
- Honest scope for the post: ChatSKU answers questions from the catalog data. If stock, delivery date or contract price are not in the connected data, it cannot answer them. Whether stock levels sync is not verified on the pages I read beyond "answers shipping and stock questions"; analyzer should confirm with the user before saying ChatSKU shows live stock.

## 9. Internal link candidates (all live; verified in the REST titles list 2026-11-26, pages loaded via fetch)

Publisher must still run a status and redirect check on each before the PUT.

| Anchor idea (2-5 words) | URL | Purpose |
|---|---|---|
| inquiries that never reach your CRM | https://chatsku.com/inquiry-tracking-seven-day-count/ | Phone/email calls as doors; counting. Hand-off, not repeated |
| turn chat questions into fixes | https://chatsku.com/buyer-chat-questions-catalog-gaps/ | The chat-side routine for catalog gaps |
| which questions go to reps | https://chatsku.com/ai-sales-agent-vs-chatbot-vs-sales-rep/ | Rep vs AI routing in depth |
| customer-specific B2B pricing online | https://chatsku.com/one-catalog-a-thousand-prices-making-tiered-b2b-pricing-work-online/ | Canonical long slug of 3039. Price barrier |
| order quantity rules | https://chatsku.com/minimum-order-quantity-b2b/ | MOQ as a call trigger |
| part number cross reference | https://chatsku.com/part-number-cross-reference/ | Fit/compatibility call trigger |
| AI catalog assistant for B2B stores | https://chatsku.com/ai-sales-assistant-b2b-ecommerce/ | Solution page, contextual commercial link |
| the human bottleneck | https://chatsku.com/human-bottleneck/ | Problem page. Do not repeat its "80%" claim |
| live demo | https://chatsku.com/demo/ | CTA |

Do not link: /pricing/, /rfq-automation-for-product-catalogs/, /lost-b2b-revenue-calculator/, /what-is-a-passive-catalog/ (dead or redirected per MUST-FOLLOW-RULES). The 3294 KPI post and the older unpublished drafts are not in the live list: do not link.

External-link cap: 2. Suggested: Gartner May 2026 release (if the link resolves for readers; it 403s to automated fetch, check in a browser) and one Sana or Digital Commerce 360 page. Label Sana as a vendor-commissioned survey in text.

## 10. Original insight the post can add

- A "keep / move / fix" sort of call types, tied to the four buyer-reported barriers: price that applies to this buyer, delivery and stock, product information and fit, and order entry effort. Plus a fifth bucket: calls that should stay calls (first purchase, complex configuration, relationship, validating something AI said).
- Hypothetical example, labeled (not a client case): a distributor's inside sales rep listing last week's calls. Use numbers only as illustrations and mark them hypothetical.
- Say plainly what a catalog assistant cannot fix: wrong stock data, a portal that cannot take a 60-line PO.

## 11. Key uncertainties and gaps

1. No primary study measures WHY B2B buyers phone instead of ordering online. The post must say this and rely on barrier surveys plus the reader's own call log.
2. Gartner primary pages return 403 to automated fetch. Gartner figures rest on a Business Wire copy (high confidence) and secondary coverage. A human should open the Gartner URLs once.
3. McKinsey B2B Pulse page timed out three times. Rule of thirds and the frequency-vs-order-size finding are search-summary only (low confidence). Drop or verify.
4. Sana surveys are vendor-commissioned; sample sizes and dates conflict across outlets for 2025 (750 vs 1,200). Quote the 2024 figure with its 1,000-buyer sample from the DC360 article, or quote 2025 without a sample size.
5. No credible, neutral cost-per-order data for phone/email vs online. Omit cost claims.
6. Whether ChatSKU shows live stock or delivery dates is not stated in the pages I read. Confirm with the user before the creator writes it.
7. Possible misattribution of the "17%" stat in live post 380. Flag to the user.
8. PAA and forum questions are inferred, not scraped.
