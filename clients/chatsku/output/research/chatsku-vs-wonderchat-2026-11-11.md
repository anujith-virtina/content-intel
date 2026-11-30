---
title: Research notes, ChatSKU vs Wonderchat for B2B catalogs and quote requests
client: chatsku
date: 2026-11-11
topic: ChatSKU vs Wonderchat, a general AI support agent trained on documents versus a catalog assistant that answers from structured catalog data and builds quote requests
audience: B2B manufacturers, distributors and wholesalers who want an AI assistant on their website that answers buyer questions and captures quote requests
stage: research
slug: chatsku-vs-wonderchat
---

# Research notes: ChatSKU vs Wonderchat (all Wonderchat pages read 2026-11-11)

Method. Every Wonderchat page was fetched on 2026-11-11 through a page-to-text extractor, so wording is the extractor's rendering. Quoted fragments are each under 15 words. Re-check exact strings in a browser before any quote goes in a draft. Labels: [WC] = Wonderchat's own page; [WC BLOG] = Wonderchat's own blog (vendor-authored marketing, usable only for what Wonderchat says about itself); [NOT PUBLISHED] = page does not say; [SEARCH SNIPPET] = seen only in a search result, not opened (do not rely on it).

Rules read: chatsku MUST-FOLLOW-RULES.md (incl. 11b), brand.md, voice.md, audience.md, chatsku-vs-competitor-2026-11-05 (row 6), chatsku-vs-algolia-2026-11-10 (format and sourcing precedent), chatsku-vs-threekit-2026-11-11 (verified/unverified list and uniqueness check only; the Threekit angle is not reused). I also listed the Distro draft headings (the Distro research file exists; I used the draft headings for the uniqueness check).

Fetch note: chatsku.com pages fetched fine through the extractor today (no 403 in this session). curl was not available to me (no Bash), so the "curl 403s" behavior was not tested; the extractor route works.

## 0. Three findings the orchestrator must see first

1. **The URL the brief named does not carry a quote-request page.** https://wonderchat.io/uses/quote-request-automation-manufacturers returned the Wonderchat HOME PAGE content on 2026-11-11 (H1 "The AI Customer Service Agent and Helpdesk, with Unlimited Seats."). The words "quote", "RFQ", "manufacturer" and "distributor" do not appear on what the extractor returned. I could not confirm an HTTP redirect. Do NOT cite that URL as a quote-request page. The real quote material is in Wonderchat's blog (see 1.5): it calls Wonderchat "an intake layer, not a CPQ or ERP."
2. **The ESAB "case study" is a headline on Wonderchat marketing pages, not a standalone case study.** No ESAB case-study page is linked (the /customers page lists 12 stories and does not include ESAB; the ESAB logo on the manufacturing use pages has no linked case study). The only ESAB wording found is the headline "Resolve 76% of ESAB's welding and cutting support questions accurately with AI", with a "30,000+ conversations" figure. It is a vendor claim, undated, with no data-source or setup detail. Do not present ESAB as proof of quoting. It is a support-question result.
3. **Wonderchat's own blog says where it is the wrong tool for this job.** It says it "does not validate a quote, set a price or configure a product visually", says it is "not a CPQ or ERP", does not answer from live ERP data (stock levels and order status need another tool), and calls itself a poor fit for large catalogs with complex setup needs. This is what makes a fair, neutral post possible: Wonderchat publishes its own boundaries, so the post can cite them.

## 1. Wonderchat facts (own pages only, fetched 2026-11-11)

### 1.1 What it is [WC home, https://wonderchat.io/]
- Describes itself as an AI customer service agent and free helpdesk with unlimited seats. Answers from your content, hands off to people when unsure. Support-team product first.
- Industries listed on home: ecommerce, education, finance, government, oil and gas, SaaS (manufacturing has its own page, 1.4).
- Also offers an AI Sales Agent and an Internal AI Agent (Slack/Teams) per the home page.
- Wording: "Live in five minutes." / "Hands over to a human when unsure" / "Handover is free. It never counts against your plan."
- Vendor stats on home (all [VENDOR CLAIM], do not reuse): 75% resolution rate, 76% of conversations resolved without a human, "Trusted by 1000+ companies", 1,744,211 conversations, 40+ languages, 4.9/5 and 4.8/5 ratings. The extractor flagged that the stat labels look inconsistent.
- Security (home): GDPR compliant, AICPA SOC 2 certified (page also says SOC 2 Type II audited), data in Frankfurt, HIPAA BAA on request. SAML SSO, PII redaction, SOC 2 report and DPA are Enterprise-plan items per the pricing page.
- Languages: "40+ languages" (home).
- Models: user can switch between model families; some limited to higher tiers (home).
- No dates on the home page.

### 1.2 Data sources it supports [WC home; WC docs]
- Home page: websites and PDFs, Google Drive, SharePoint, Shopify. Confluence appears in the integrations list under document management.
- Docs index (https://docs.wonderchat.io/llms.txt): pages for managing webpages and websites, uploaded files (PDFs), video and audio files, Zendesk and Freshdesk tickets and knowledge bases, private-site crawling, "Training on Custom Instructions and Q&As", website re-crawling, version restore.
- Docs "Training your Chatbot" (https://docs.wonderchat.io/setup-guides/training-your-chatbot.md): says only that it can be trained on "a wide variety of data sources and formats." File-type list, size limits and spreadsheet/CSV/Excel handling are [NOT PUBLISHED] on that page. Spreadsheet or structured-catalog ingestion is not documented in anything read.
- Pricing page (see 1.7): per-agent webpage and file limits by plan (file training measured in characters).
- Docs front page: "from your own website or files in under 5 minutes."

### 1.3 Handoff and live chat [WC home, docs, pricing]
- Home: escalates to a person when unsure; priority set, reply drafted; teammates can take over a live chat; free help desk with shared inbox and AI-drafted replies; unanswered questions go to a review inbox.
- Docs "Human Handover": says users can "escalate their interactions from the chatbot to live human support." Two guides linked (email handover, live chat setup). Triggers and notification routing are [NOT PUBLISHED] on that page.
- Pricing: live chat handover is on the Free plan (listed). Wonderchat's blog says handoffs go by email or to its own help desk on every plan, and to Zendesk or Freshdesk from Basic [WC BLOG, manufacturing search tools page].

### 1.4 Manufacturing pages [WC]
- https://wonderchat.io/industry/manufacturing (2026-11-11): H1 "Answer every product and spec question, from your own catalogs." Says the agent answers "Part numbers, specs and compatibility" from your catalogs and docs and cites sources; "answers buying questions when interest peaks and routes qualified prospects to the sales team"; "Launch your agent the same day, not next quarter"; "Your help desk feeds the answers; your CRM receives the leads." ESAB is not mentioned on this page.
- https://wonderchat.io/uses/ai-customer-service-manufacturing-companies and /uses/chatbot-manufacturing-customer-support (2026-11-11): same H1 as the home page; ESAB headline and logo; section label "AI Website Agents for complex product catalogs"; no RFQ or quote text; no ERP or stock text; no catalog-ingestion detail; no dates.
- https://wonderchat.io/uses/ai-support-manufacturing-products (2026-11-11): same home-page content; no date.

### 1.5 Quote requests, from Wonderchat's own blog [WC BLOG]
Source: https://wonderchat.io/blog/quote-automation-tools-manufacturing (published July 20, 2026; last updated October 22, 2026; author Vera Sun, co-founder). Vendor-authored.
- Role: "Wonderchat is an intake layer, not a CPQ or ERP." It answers pre-sales questions, asks qualifying questions you set, and collects RFQ details in structured form (project details, quantities, materials, specs), then hands the conversation to a person with the full transcript.
- It does not generate final quotes with bills of materials or labour cost breakdowns.
- Data sources named: spec sheets, compliance manuals, product catalogs. Technical answers show the source page.
- CRM sync: qualified data goes to HubSpot or Salesforce, or other systems through Zapier. Setup time for Wonderchat not stated on that page.
- Pricing line on that page: free plan with 50 AI replies refilled monthly.
- The same page names other tools (Epicor CPQ, Salesforce CPQ, Zoovu, QuoteWerks, Odoo, SAP Ariba) with its own opinions. Do not repeat its opinions about them.

Other Wonderchat blog statements about itself (vendor-authored, update dates all Oct 22, 2026; front-matter publish dates shown by the extractor are Nov 10, 2026 on several pages while bylines show earlier dates, so the dating on these pages is inconsistent. Cite as "Wonderchat blog, checked 2026-11-11"):
- https://wonderchat.io/blog/ai-search-tools-manufacturing: Wonderchat answers from "your catalog, spec sheets, manuals, website and files." It does not answer from live ERP data, so stock levels and order status need a different tool. AI Sales Agent asks qualifying questions for quote requests and routes leads to HubSpot (from Basic) or Salesforce. Knowledge bases over 500 documentation pages take a median of 15 days to go live (per the page); the page calls Wonderchat a poor fit for large catalogs with complex setup needs and a fit for small manufacturers or technical product teams.
- https://wonderchat.io/blog/oem-ai-product-support (published April 13, 2026; updated Oct 22, 2026): ingests spec sheets, certifications, maintenance manuals, CAD data summaries; every response cites document, section and page; says "80% of agents go live the same day" and over 500 pages takes a median of 15 days; does not take multi-step actions (recommends other vendors for placing orders or changing accounts); ambiguous queries are escalated; names retrieval pulling an archived policy as the most frequent failure; does not describe pricing or quote handling. ESAB cited as a multi-site, multi-language rollout.
- https://wonderchat.io/blog/guided-selling-software-b2b (updated Oct 22, 2026): Wonderchat "does not validate a quote, set a price or configure a product visually"; recommended for complex product knowledge and rep onboarding, small teams to mid-market.
- https://wonderchat.io/blog/ai-customer-support-solutions (Wonderchat alternatives page about itself): the page does not mention ChatSKU. Says Wonderchat "does not take actions such as refunds or account changes" and lists when other tools fit better.
- Wonderchat publishes comparison and "alternatives" posts about itself (for example vs Chatbase, https://wonderchat.io/blog/chatbase-wonderchat-features-analysis, only seen in a search result). None names ChatSKU. These posts are inconsistent on Wonderchat's own plan prices (see 1.7), so cite only the pricing page.

### 1.6 Integrations [WC, https://wonderchat.io/integrations]
- Messaging: Dialpad, Slack, Microsoft Teams, Discord, Telegram, Messenger, Instagram, WhatsApp, Twilio. CRM: HubSpot, ActiveCampaign, Salesforce Pardot, Microsoft Dynamics 365, Oracle Eloqua, Marketo. Helpdesk: Zendesk, Freshdesk, Kustomer. Documents: Google Drive, SharePoint, Confluence. Calendars: Calendly, Cal.com. Storefront: Shopify, WordPress. Automation: Zapier.
- No ERP, product catalog or quoting tool is named. WooCommerce, Magento and BigCommerce are not named. Home page also says "over 5000 integrations" (presumably via Zapier; the page does not say how). Docs list an API, MCP access (Basic and above per pricing page), webhooks and a client SDK.
- Safe wording: "Wonderchat's integrations page names Shopify and WordPress for storefronts and no ERP."

### 1.7 Pricing (published plan names and limits) [WC, https://wonderchat.io/pricing, 2026-11-11]
Billing monthly or yearly; yearly saves 17%.

Help desk and customer service agent plans: Free ($0, "free forever", 50 AI replies a month, 2 seats, 1 agent, 100 webpages per agent, 10K characters of file training, manual recrawl, "not a trial", no card); Starter ($32.50/mo shown, 500 AI replies, unlimited seats, 200 webpages, 500K characters of files, monthly retraining); Basic ($125/mo shown, 3,000 AI replies, 2 agents, 1,000 webpages, 3M characters, API and MCP, HubSpot and ActiveCampaign, lead routing); Scale ($417/mo shown, 10,000 AI replies, 4 agents, 2,000 webpages, 10M characters, weekly retraining, advanced lead routing and custom lead fields); Enterprise (starts at $1,499, contact sales, custom credits, unlimited webpages, SAML SSO, audit log, PII redaction, SOC 2 report, complex lead qualification, custom CRM integration, Salesforce, guided setup, badge removed).
AI Sales Agent plans: Basic ($125/mo, 5,000 message credits, 2 website pipeline agents), Scale ($417/mo, 25,000 credits, HubSpot handoff, advanced qualification questions, routing by visitor intent), Enterprise (from $1,499).
- Overage: not priced. Page says an email arrives at 80% usage and the agent stops responding if you do not top up credits; top-up price not shown.
- No free trial; permanent free plan instead.
- INCONSISTENCIES on Wonderchat's own pricing page: the FAQ lists $39 Starter, $149 Basic, $499 Scale versus card prices of $32.50, $125, $417 (likely the yearly-billed monthly rate, not explained); Basic and Scale names reused for both the help desk and Sales Agent tiers; Enterprise "contact sales" and "starts at $1,499" both shown. For the post: quote plan NAMES and the free plan limits; if any dollar figure appears, state both sets or none. Recommended: name the free plan (50 AI replies a month) and say paid plans scale by AI replies and are published; no arithmetic.
- Not published: what one "AI reply" costs beyond the plan; cost of Wonderchat's setup help; cost per seat (it says seats are free on paid plans).

### 1.8 ESAB (see 0.2)
Only these statements, all vendor claims on Wonderchat pages: headline about 76% of welding and cutting support questions, 30,000+ conversations, "a wrong answer is a safety issue" framing, multi-site and multi-language deployment per its blog. No date, no setup time, no sources named. Wonderchat search results are the only place ESAB and Wonderchat appear together; ESAB's own site did not mention Wonderchat in the search I ran (so [UNVERIFIED] by ESAB). If used at all: "Wonderchat says..."; better to omit the number.

### 1.9 Not found
- A Wonderchat page that lists quote-request automation for manufacturers under that URL (see 0.1).
- Spreadsheet/CSV/Excel catalog ingestion, customer-group pricing, tiered pricing, per-buyer price display, product variants, MOQ rules: none described on any page read. Say "not published on the pages checked", never "Wonderchat cannot".
- Customer count beyond the "1000+" homepage claim; no independent verification.

## 2. ChatSKU facts (brand.md and chatsku.com, checked 2026-11-11)

Entity sentence (keep identical across posts): ChatSKU is an AI catalog assistant for B2B manufacturers, distributors and wholesalers. It turns your existing catalog (PDF, Excel, CSV or ERP export) into a 24/7 assistant that answers buyer questions, builds quotes and captures leads, installed with one line of code and no site rebuild.

Verified (source, 2026-11-11 unless noted)
- Setup: "One line of code, one day." and "Most teams go live in under 4 hours." (/features/). FAQ: "Most businesses go live the same day" (/faq/). Use one phrase: "one line of code, live in under a day".
- Catalog input: upload a CSV, upload a PDF catalog (AI extracts products), or enter manually in the dashboard (/faq/). Excel appears in brand.md and the home page ("PDF, Excel, whatever you have"). Ecommerce platform or ERP: ChatSKU can "connect to your backend and sync your catalog directly" under white-glove onboarding (/faq/).
- Quote flow: buyers build quote requests in chat; you review them in your dashboard, apply pricing or discounts, add notes and send the quote back (/faq/).
- Customer groups: "create customer groups and assign group-based discounts"; they apply automatically (/faq/). Paid plans only; excluded from the free trial (/chatsku-pricing/, per 2026-11-05 and 2026-11-10 research).
- Maintenance: "You can update products anytime through the dashboard" (/faq/). Onboarding help included; white-glove handles initial import. Who maintains the catalog long term is [NOT PUBLISHED].
- Security: "All data is encrypted in transit and at rest" (/faq/). Do not add GDPR or DPA claims without re-checking (earlier research recorded them; not re-confirmed today).
- Free trial exists (/faq/). Do not quote trial limits or any prices (pages conflict; precedent from the Algolia and Distro posts).
- Platform pages: Magento, BigCommerce, Shopify B2B (/features/); WooCommerce page from earlier research.
- Quote handling and complex queries (/complex-configuration/, per 2026-11-11 Threekit notes): multi-attribute queries in one message, results only from catalog products, routed into a quote workflow.
- Built by the Virtina team, 14 years (brand.md). Mention at most once.

UNVERIFIED or must not claim (carry-over, re-confirmed today)
- Stock or inventory checks: not covered in the FAQ or features page. Do not claim.
- Named ERP connectors: none named. Describe sync only as "connect to your backend" under white-glove onboarding.
- Live AI-to-human transfer: not described; write "a quote request your team reviews". Note the FAQ says every customer has direct access to the support team after launch (that is customer support, not buyer handoff).
- Languages: not covered in the FAQ or features page. Do NOT compare language count; Wonderchat claims 40+.
- Analytics: not on the features page today; brand.md lists real-time buyer-intent analytics; keep it out of criteria or label "paid plans per pricing page".
- Phone agent ("Kate"), home-page 2% conversion stat, "every plan includes every feature", speed or accuracy figures: exclude.
- Do not claim ChatSKU is a CPQ, a configurator, a support helpdesk, or has multi-channel messaging. State plainly it is not a customer-support helpdesk.
- Do not say ChatSKU is "trained on" documents in the Wonderchat sense without checking; say "reads your catalog" and keep the structured-data claim to what brand.md and /faq/ support (CSV with column mapping, PDF extraction, customer groups).

## 3. Uniqueness check (2026-11-11)

Sweep: grep of 51 local ChatSKU drafts for "wonderchat" and "chatbase": 0 hits. No post names Wonderchat. Live /blog/ page 1 (fetched 2026-11-11): newest is ChatSKU vs Algolia (Nov 10), Distro (Nov 9), Zoovu (Nov 6), HumCommerce (Nov 5), best platforms (Nov 4), catalog-ready (Nov 3), inquiry count (Nov 2), AI sales agent vs chatbot vs sales rep (Oct 31). No Threekit post exists (dropped).

Post-by-post (headings from local drafts or the live page; where I could not read the body I say so)
- 4234 vs Algolia (`/chatsku-vs-algolia/`, live Nov 10): H2s include "Who has to build the buyer experience?", "Can each one show the right products and prices to each buyer?", "Can each one build a quote, and what happens after the buyer picks a product?", "How do ChatSKU and Algolia compare on 12 criteria?", "What does each one cost, and what is actually published?", "How long does each take to go live, and who keeps it running?", "Should you choose Algolia, ChatSKU, or both?" (three H3s). Fence: the "who builds it / who keeps it running / one, the other, or both" skeleton is Algolia's. Reuse the device (a choose-one-or-both section) only with different wording and shape.
- 4175 vs Distro (`/chatsku-vs-distro/`): "Gate 1..4" H2s (quote bottleneck inside team vs front door; what sits behind the embed; what the rollout asks of you; live ERP vs catalog prices) and "When should you not choose ChatSKU?". Do not reuse "Gate" or "not choose ChatSKU" as headings.
- 4119 vs Zoovu (`/chatsku-vs-zoovu/`): "Are you solving finding and asking, or configuring and quoting?", "What does each one do with a PDF or Excel catalog?", "How do quotes differ, a request or a configuration?". The PDF/Excel catalog H2 is the nearest neighbour to a "what each needs to start" section. Take a different lane (data shape vs document corpus).
- 4095 vs HumCommerce: delivery models (phased project vs self-serve), catalog/platform/ERP data, customer-specific pricing and quotes.
- 294 `/best-b2b-catalog-chatbots-2026/` (live roundup): per earlier notes ranks ChatSKU #1 and names HumCommerce, Algolia, Zoovu, Coveo, Bloomreach, Tidio. Wonderchat not named there (0 hits in the draft). Link as the roundup; do not re-rank. Not re-read in full today.
- 266 `/b2b-catalog-conversion-rate/`: find-to-buy conversion frame, Algolia comparison table with factual problems flagged in the Algolia research; not a lane for this post. Its note on 3956 not needed.
- 4090 build-or-buy: headings "What does a B2B catalog assistant have to do beyond answering questions?", "What do you build on a model API...", "How do the three paths compare?", "What does owning an assistant cost after launch?", "When is building the right call?", "What does a hybrid look like?", "How do you test the decision in 30 days?". The "hybrid" and "30-day test" devices are used. Do not reuse; also covers a "model API / do it yourself" path, which overlaps a document-trained bot only loosely.
- 4078 best platforms: four-platform comparison framed by what an assistant needs from the platform; no overlap. Fenced against 685, 1455, 1056.
- 3956 `/ai-sales-agent-vs-chatbot-vs-sales-rep/` (live Oct 31, Format D): H2s "What is the difference between an AI sales agent, a chatbot, and a sales rep?", "How do they compare side by side?" (8 rows: product question in plain language, buyer-specific pricing, 9 p.m. and weekends, typo or vague question, complete quote request, negotiates terms, builds trust on a large account, cost per extra question), "When does a chatbot fall short for a B2B distributor?", "What does an AI sales agent do that a chatbot cannot?", "What should you ask a vendor before you choose an AI sales agent?", "What does a mixed model look like in practice?". It frames "rule-based chatbot" vs "AI sales agent" generically with no vendor named. A Wonderchat post must NOT reuse that row set or the "chatbot falls short for a distributor" claim; Wonderchat is an LLM support agent, not a rule-based bot, so do not call it a "rule-based chatbot" either.
- 3461 ChatGPT vs a catalog chatbot: could not read its headings (not on page 1 of /blog/, no local draft, and a search returned no ChatGPT page). Treated as an adjacent "general tool vs catalog tool" post. Risk: this post's thesis "a general AI tool vs a catalog-built assistant" overlaps 3461's. Orchestrator should have the analyzer fetch 3461 and diff H2s before finalising.
- 2468 how-ai-product-search-works: retrieval mechanics (embeddings, BM25/hybrid, RAG grounding and refusal). Do not touch; link only if needed.
- 296 not asked. 266 and 294 both contain unverified or stale competitor claims noted in the Algolia research; not repeated here.

Open angle (what is free)
- "What each one needs from you to start, and who keeps it right." A support agent trained on pages and documents (Wonderchat: website, PDFs, Drive, SharePoint, Shopify; answers cite the source page) versus a catalog assistant fed structured product data (ChatSKU: CSV with column mapping, PDF extraction, customer-group discounts, quote requests reviewed in a dashboard). No existing post separates "document corpus" from "structured catalog" as the deciding input, and no existing post covers a support-first helpdesk product. This is different from: Algolia (developer build), Distro (rep-side ERP quoting), Zoovu (finding vs configuring), HumCommerce (agency delivery), 3956 (bot vs agent vs rep), 4090 (build vs buy).
- Second lane: Wonderchat publishes a free plan, a published price ladder and a free help desk, while ChatSKU's free trial excludes customer groups and tiered pricing. A fair "what you can try for free on each" and "what each actually includes at start" section is open (careful: no ChatSKU prices or trial limits quoted).
- Third lane: "both" pattern. Support questions (orders, returns, policies) in a helpdesk agent; product, price and quote questions in the catalog assistant. Neither vendor documents an integration. Say "no documented integration".
- Suggested format: Format B (reader questions as H2s) fits best because Algolia and Distro were Format D and Zoovu B; or Format D with different devices. The analyzer decides; rotation rule says not A.
- Money page support: link /ai-sales-assistant-b2b-ecommerce/ and /features/ and /rfq-automation-manufacturers/; link 3956 and 294 once each.

## 4. Product-fit verdict (honest)

Fit with brand.md themes: medium to weak. Owned themes: after-hours capture, quote workflow, customer-group and tiered-pricing complexity, catalog-to-chat without rebuilds, ROI on lost leads. This comparison touches quote workflow, customer-group pricing and no-rebuild setup directly, so the product fit is better than Threekit (different job) and Distro (rep-side). But the fit is weaker than Algolia because:
- Wonderchat is a support and helpdesk product; its manufacturing story is product questions answered from documents, plus lead capture into a CRM. It explicitly disclaims quoting and pricing. The overlap with ChatSKU is "answer product questions and capture a lead", which is real but partial.
- Wonderchat does not publish customer groups, tiered pricing, structured catalog import or stock lookups, and ChatSKU does not publish stock checks or named ERP connectors either. Both are thin on the same enterprise-ERP points, so the comparison cannot be won on those.
- A "who wins" frame would be unfair and misleading. The honest frame: different inputs, different jobs. Wonderchat is the better fit for a manufacturer whose main pain is support and technical-document questions from existing customers (multilingual, helpdesk workflows, Zendesk or Freshdesk handoff, SOC 2 and enterprise security items). ChatSKU is the better fit for a buyer-facing catalog with customer groups, price tiers and quote requests, live in about a day.
- Demand: no keyword or Trends data collected today. Wonderchat appears in "distributor chatbot" results (per 2026-11-05 research). "Wonderchat alternatives" is a plausible query because Wonderchat publishes its own alternatives posts, but I could not measure it. Never promise AI citations or traffic.
- Verdict: publishable under rule 11b and worth doing if framed as scope and inputs; weaker fit than Algolia. If the user wants stronger product fit, "ChatSKU vs HumCommerce"-style quote-workflow comparisons already cover that ground, and this is an acceptable additional entity in "general chatbot vs catalog assistant" AI answers.

## 5. Comparison criteria (12 rows)

All Wonderchat cells trace to Wonderchat's own pages checked 2026-11-11. ChatSKU cells trace to brand.md or chatsku.com checked 2026-11-11. "Not published" means not on the pages checked.

| # | Criterion | Wonderchat | ChatSKU | Source and date |
|---|---|---|---|---|
| 1 | What it is | AI customer service agent with a free helpdesk, plus an AI Sales Agent | AI catalog assistant for B2B manufacturers, distributors and wholesalers | wonderchat.io home; brand.md, 2026-11-11 |
| 2 | Built for | Support teams across ecommerce, SaaS, education, finance, government, oil and gas; a manufacturing page for product and spec questions | B2B product catalogs, buyer questions and quotes | wonderchat.io home, /industry/manufacturing; chatsku.com home, 2026-11-11 |
| 3 | What you give it to start | Website pages, PDFs, files, Google Drive, SharePoint, Shopify; Q&A and custom instructions | CSV, PDF catalog or manual entry; platform or ERP data synced during onboarding | wonderchat.io home, docs index; chatsku.com/faq, 2026-11-11 |
| 4 | Structured catalog data (spreadsheet, variants, price tiers) | Not published on the pages checked | CSV with column mapping; group-based discounts | wonderchat.io docs; chatsku.com/faq, 2026-11-11 |
| 5 | Answering product and spec questions | Answers from your catalogs and docs and cites the source page | Answers from your catalog data; results come from catalog products | wonderchat.io/industry/manufacturing; chatsku.com/complex-configuration, 2026-11-11 |
| 6 | Quote requests | Collects RFQ details in structured form and passes them to your CRM or quoting tool; says it is not a CPQ or ERP and does not generate final quotes | Buyer builds a quote request in chat; your team reviews, adjusts pricing or discounts and sends it from the dashboard | wonderchat.io/blog/quote-automation-tools-manufacturing; chatsku.com/faq, 2026-11-11 |
| 7 | Customer groups and tiered pricing | Not published on the pages checked | Customer groups with group-based discounts; paid plans only, not the free trial | wonderchat.io pricing, docs; chatsku.com/faq, /chatsku-pricing, 2026-11-11 |
| 8 | Handoff to people | Escalates when unsure, live chat takeover, free help desk, email or Zendesk and Freshdesk routing | Quote request goes to your dashboard; live AI-to-human transfer not described | wonderchat.io home, docs; chatsku.com/features, 2026-11-11 |
| 9 | Systems it connects to | Helpdesks, CRMs (HubSpot, Salesforce, Dynamics 365), messaging apps, Shopify, WordPress, Zapier; no ERP named | Magento, BigCommerce, Shopify B2B and WooCommerce pages; ERP sync via onboarding, no connectors named | wonderchat.io/integrations; chatsku.com/features, 2026-11-11 |
| 10 | Time to go live | "Live in five minutes" on the home page; its blog says over 500 pages take a median of 15 days | "One line of code, live in under a day"; most teams under 4 hours (vendor claims) | wonderchat.io home and blog; chatsku.com/features, /faq, 2026-11-11 |
| 11 | Pricing model | Published plans: Free (50 AI replies a month), Starter, Basic, Scale, Enterprise from $1,499; plan figures conflict between the cards and the FAQ | Pricing page exists; figures not quoted here; free trial excludes customer groups and tiered pricing | wonderchat.io/pricing; chatsku.com, 2026-11-11 |
| 12 | Free way to try it | Permanent free plan, "not a trial", no card | Free trial with your own catalog | wonderchat.io/pricing; chatsku.com/faq, 2026-11-11 |

Optional extra rows (use only if the analyzer wants 13+): Languages (Wonderchat says 40+; ChatSKU not published); Security (Wonderchat: SOC 2 and GDPR claims, Frankfurt hosting; ChatSKU: encrypted in transit and at rest); Stock or order lookups (Wonderchat's blog says it does not answer from live ERP data; ChatSKU not stated). Rows 4, 5, 7 and 8 need "not published" wording on one side. Row 10: both are vendor claims; do not rank; show Wonderchat's own 500-page caveat. Row 11: ChatSKU cell quotes nothing by design.

### When Wonderchat is the better fit (all from its own pages)
- Your main load is support questions from existing customers (documents, policies, product guides), and you want a helpdesk, shared inbox and Zendesk or Freshdesk handoff.
- You need multiple channels (WhatsApp, Slack, Teams) and 40+ languages.
- You want a published, self-serve ladder starting at a free plan and security items such as SOC 2 and SAML SSO on Enterprise.
- Wonderchat's own words: it is for small manufacturers or technical product teams, answers from documents, and routes quotes to your CRM.

### When ChatSKU is the better fit (brand.md and its pages)
- Your catalog is a CSV, spreadsheet or PDF of SKUs with customer groups and price tiers, and buyers need prices and quote requests, not only an answer.
- You want buyers to build a quote request in chat and your team to review and send it, live in under a day.
- You do not need a helpdesk, multi-channel messaging or a documented live handoff.

### Both
Support questions (orders, returns, policies) go to a helpdesk agent. Product, price and quote questions go to the catalog assistant. Neither vendor documents an integration. Say "verify with both vendors".

## 6. Real buyer questions (inferred, not scraped; no PAA tool)

1. Is Wonderchat a chatbot, a helpdesk or a sales tool? (Its home page: AI customer service agent and free helpdesk; it also has an AI Sales Agent.)
2. Can Wonderchat answer product and spec questions from my catalog? (Its manufacturing page says it answers from your catalogs and docs and cites the page.)
3. Can Wonderchat build a quote? (Its own blog: it collects RFQ details and passes them on; it is not a CPQ or ERP and does not generate final quotes.)
4. Does Wonderchat handle customer groups or tiered pricing? (Not published on the pages checked.)
5. How long does Wonderchat take to set up? ("Live in five minutes" on the home page; over 500 pages a median of 15 days on its blog.)
6. How much does Wonderchat cost, and is there a free plan? (Free plan with 50 AI replies a month; Starter, Basic, Scale published; Enterprise from $1,499; the FAQ and cards disagree on dollar figures.)
7. What does Wonderchat need from me to start? (Pages, PDFs, files, Drive or SharePoint, Q&A; a spreadsheet catalog is not described.)
8. Can I use a support agent and a catalog assistant together? (Not documented by either vendor; the sensible split is support questions versus product and quote questions.)

## 7. Honest gaps and risks

- The quote-request page URL in the brief returns home-page content; no dedicated quote page exists in what I could read. A previously noted "quote-request automation" use-case page is actually a blog post (1.5). Cite the blog, not the URL.
- ESAB: a headline and logo only. No dedicated case study, no date, no setup or data-source detail; no ESAB-side confirmation. Safer to omit the 76% figure or attribute it clearly ("Wonderchat says").
- Wonderchat's own pages disagree on dollar prices (cards vs FAQ vs blog posts, and a Wonderchat blog post shows $29 to $299 tiers in another snippet [SEARCH SNIPPET]). Quote only plan names and the free-plan limit. Wonderchat's blog dates are also inconsistent (byline vs front-matter vs updated).
- Wonderchat's data-source docs are thin on file types and spreadsheet handling; say "not published on the pages checked".
- ChatSKU side is thin where Wonderchat is strong: helpdesk, multichannel, languages, SOC 2, live handoff, ticket sync, a permanent free plan. State this plainly, as the Algolia and Distro posts did. Ask the owner for: (a) approved one-sentence description of what happens when a buyer submits a quote (who is notified), (b) whether ChatSKU supports multiple languages, (c) approved pricing and trial wording, (d) whether to link to Wonderchat at all (rules allow max 2 external links, dated, to the competitor's own pages; suggested: https://wonderchat.io/pricing and https://wonderchat.io/blog/quote-automation-tools-manufacturing).
- Do not use Wonderchat's own claims about other tools (it ranks and opines about Epicor, Salesforce CPQ, Zoovu, Threekit and others).
- Do not repeat sibling skeletons: "What are X and Y", "Gate 1..4", "Should you choose X, Y or both?" with three H3s, "Can I use both?" and "Does either publish pricing?" FAQ wording as written, "chatbot falls short for a distributor". Entity sentence may be reused.
- Voice rule check: brand.md bans calling ChatSKU "just a chatbot" and says never say "chatbot" alone; Wonderchat is a "support agent"; do not label it "just" anything. No em dashes in the post.
- Demand: no data. Never promise AI citations or traffic.
- Wonderchat is a stable entity, but its pages may change; put the check date 2026-11-11 beside every claim and re-fetch the pricing and quote pages on publish day.
- No disparagement: phrase gaps as "not published on the pages we checked".

## 8. Link suggestions (verify 200 before use)

Internal: https://chatsku.com/ (home), /demo/, /signup/, /features/, /faq/, /ai-sales-assistant-b2b-ecommerce/, /rfq-automation-manufacturers/, /complex-configuration/ (fetched 200 on 2026-11-11 per Threekit notes), /chatsku-vs-algolia/, /chatsku-vs-distro/, /chatsku-vs-zoovu/, /ai-sales-agent-vs-chatbot-vs-sales-rep/ (live Oct 31, 2026), /best-b2b-catalog-chatbots-2026/ (294, link once).
External (max 2): https://wonderchat.io/pricing, https://wonderchat.io/blog/quote-automation-tools-manufacturing.

## Sources (all fetched 2026-11-11)
- https://wonderchat.io/ and https://wonderchat.io/pricing
- https://wonderchat.io/uses/quote-request-automation-manufacturers (returned home page content, see 0.1)
- https://wonderchat.io/industry/manufacturing
- https://wonderchat.io/uses/ai-customer-service-manufacturing-companies
- https://wonderchat.io/uses/chatbot-manufacturing-customer-support
- https://wonderchat.io/uses/ai-support-manufacturing-products
- https://wonderchat.io/customers
- https://wonderchat.io/integrations
- https://wonderchat.io/blog/quote-automation-tools-manufacturing
- https://wonderchat.io/blog/ai-search-tools-manufacturing
- https://wonderchat.io/blog/oem-ai-product-support
- https://wonderchat.io/blog/guided-selling-software-b2b
- https://wonderchat.io/blog/ai-customer-support-solutions
- https://docs.wonderchat.io, /llms.txt, /setup-guides/training-your-chatbot.md, /setup-guides/collecting-leads-with-your-chatbot.md, /setup-guides/human-handover-for-your-chatbots.md
- https://chatsku.com/features/, /faq/, /blog/, /ai-sales-agent-vs-chatbot-vs-sales-rep/
- Search results only (not opened): https://wonderchat.io/blog/chatbase-wonderchat-features-analysis; a search for an independent ESAB source returned no Wonderchat mention on ESAB's own site
