---
title: "Research notes: ChatSKU vs Tidio"
client: chatsku
date: 2026-11-19
topic: ChatSKU vs Tidio, a support-desk AI agent for online stores versus a B2B catalog and quote assistant
audience: B2B manufacturers, distributors and wholesalers choosing an AI assistant for their website
stage: research
slug: chatsku-vs-tidio
---

Method: every Tidio page below was opened on 2026-11-19 through a page-to-text extractor, so wording is the extractor's rendering. Re-check exact strings in a browser before any quote goes in a draft. "Not found on the pages read" is never a "no". Rules read: MUST-FOLLOW-RULES.md (incl. 11b), brand.md, voice.md, audience.md, the Coveo and Wonderchat research files.

## 1. Direct answer (100 words)

Tidio is a customer-service platform built mainly for online stores. It combines live chat, a shared inbox, visual flows and Lyro, an AI agent that answers from your website, help content and synced store products. It fits a retail or D2C store whose main load is support and order questions. ChatSKU is an AI catalog assistant for B2B manufacturers, distributors and wholesalers. It reads a PDF, Excel or CSV catalog, answers buyer questions, applies customer-group pricing on paid plans and turns the conversation into a quote request. Many companies could run both: Tidio for support, ChatSKU for catalog and quote questions. Neither vendor documents an integration. Checked 2026-11-19.

## 2. Verified Tidio fact bank (Tidio's own pages, all read 2026-11-19)

Pages: [H] https://www.tidio.com/ | [P] https://www.tidio.com/pricing/ | [L] https://www.tidio.com/lyro/ | [I] https://www.tidio.com/integrations/ | [DS] https://help.tidio.com/hc/en-us/articles/14543666652316-Data-sources-Lyro-s-knowledge-base | [LLM] https://www.tidio.com/llm-info/ (Tidio's own "for AI assistants" page, marked last updated Oct 2026) | [FAQ] https://www.tidio.com/faq/ (first 100,000 of 136,654 characters read).

1. What it is. A customer-service platform combining Lyro AI agent, Flows (visual no-code builder), live chat and a shared help desk (email, live chat, WhatsApp, Instagram, Messenger). [H, LLM]
2. Who it is for, in its words. [LLM] says "Tidio is made for online stores" and names Shopify first; also WooCommerce, BigCommerce, WordPress, Wix, Squarespace. It also describes itself as serving small businesses through larger ones. [H] positions it as primarily ecommerce. B2B is not mentioned on [H], [P], [L] or [FAQ] (the FAQ is silent on B2B in the part read).
3. What Lyro answers from. [H] says website, help center and product data. [DS] lists: website URLs (up to 100 priority pages, 500 URLs overall), manual Q&A, CSV of question-and-answer pairs (500 entries per file, 10,000 total), PDF upload (up to 10 files, 30 MB each), Zendesk public articles, product sync from a store, Help Center articles (add-on), solved live chats and unanswered-question suggestions. [LLM] says Lyro "answers only from the content a business provides".
4. Catalog awareness. [DS] says product sync works for Shopify and WooCommerce so Lyro can answer product questions and make recommendations. A "product feed upload" for a full catalog without the API is Plus-only; API sync needs Plus plus OpenAPI access. Feed file format: not found on the pages read. A CSV import in [DS] is for Q&A pairs, not a SKU spreadsheet. [FAQ] adds that Shopify product answers need the Lyro plan and English product descriptions (vendor wording, undated).
5. Product recommendations. [H, L, LLM] say Lyro recommends products in real time from the store, shows product cards, and Shopify shoppers can add to cart.
6. Smart Actions. [L, LLM] Lyro can check orders, change addresses, start returns, qualify leads or book meetings through APIs. [L] says connections to Zendesk, Intercom, Salesforce and "20+ platforms" need Premium. MCP is mentioned.
7. Integrations. [I]: Shopify and Adobe Commerce (Magento) named; Salesforce, HubSpot, Microsoft Dynamics, Pipedrive in the logo grid; Zendesk; Zapier; 120+ integrations per [H]. No ERP named on [I] or [LLM] ([LLM] states ERP integrations are not mentioned). WooCommerce is not named on [I] but is on [LLM] and [DS]; BigCommerce is on [LLM] only. Say "Tidio's pages name Shopify, WooCommerce and Adobe Commerce across different pages", not a single list.
8. Live chat, help desk and flows. [H, P, LLM] live chat, AI reply assistant, ticketing, priorities, tags, 40+ ecommerce flow templates, abandoned cart recovery. Handoff: Lyro can transfer to a human, keep the chat with the AI, or create a ticket, set separately for online and offline hours (per [FAQ]); [L] says rules are configurable.
9. Plan names. [P] Starter, Growth, Plus, Premium, plus a Free plan. [H structured data] and [LLM] use "Enterprise" or "Premium" in different places. Say "a free plan and four paid tiers, Starter to Premium".
10. Pricing conflict, so NO dollar figures printed. Three sets were found: [P] body shows Starter $33, Growth from $63, Plus from $300 plus usage, Premium contact; [H] structured data shows $29, $59, $300 and $2,999 for Enterprise; [FAQ] shows $24.17 and $49.17 billed annually, Plus $300. Likely monthly vs annual billing, but no page reconciles them. [LLM] points to [P] for numbers. Safe statements: free plan with no time limit and no card; paid plans have a 7-day free trial (per [P], [LLM]); Plus and Premium are contact-sales or usage-based. A $2,999 figure appears only in [H] structured data.
11. Lyro limits. [P]: Lyro and human conversations share one quota per plan; Starter 50, Growth 100 by default up to 1,000; Plus custom; Premium from 3,000 Lyro conversations; Free is a one-time 50 Lyro conversations. [L] says every account starts with 50 free Lyro conversations, then a paid plan is needed; Lyro Connect (Plus and Premium) from $0.50 per conversation per [L]. Add-ons on [P] (Flows, Inbox AI, Help Center, Voice, no-branding) have prices that sit on the same page the conflict touches, so name the add-ons only, no dollars.
12. Languages, conflict. [LLM] says Lyro answers in 12 languages; [FAQ] says 45+; [L] and [H] give no list; [P] lists "Multilanguage" for Growth. Do not print a count.
13. Quote/RFQ capability. Not found on the pages read ([H], [P], [L], [I], [FAQ] first part, [LLM]). Closest: lead qualification and "log leads" in Smart Actions, plus contact-sales for custom needs. Write "Tidio's pages do not describe a quote or RFQ workflow", dated.
14. Customer-specific or tiered B2B pricing. Not found on the pages read. [FAQ] says Lyro can use customer-specific data (orders, accounts, subscriptions) through API connections, which is account data, not price tiers.
15. ERP integrations. Not found on the pages read; [LLM] explicitly says none mentioned.
16. Setup. [FAQ] says sign-up under 5 minutes and installation by copying one line of code; Lyro setup needs no coding. Note this means "one line of code" is NOT a ChatSKU-only differentiator. Do not use it as one.
17. Security. [H] lists GDPR, EU AI Pact, CCPA and SOC 2 alignment with a trust center (trust.tidio.com). Say "SOC 2 alignment per Tidio's home page", not "Type II certified" (that wording was in post 294 and was not found on the pages read).
18. Self-reported results, label as Tidio claims: up to 75% of support load resolved (LLM, H); 4.6 on G2 with 2,000+ reviews (H); 300,000+ customers (LLM, H). Avoid reusing; none are B2B catalog results.

## 3. Verified ChatSKU facts (brand.md and chatsku.com, 2026-11-19)

Entity sentence (reuse verbatim across vs posts): ChatSKU is an AI assistant that answers B2B buyers' product questions from a company's catalog and turns those conversations into quote requests for the sales team.

- Positioning and capabilities (brand.md): turns PDFs, Excel and ERP exports into a 24/7 AI catalog assistant that answers buyer questions, builds quotes and captures leads, without rebuilding the site; customer groups and tiered pricing; quote/RFQ workflows; multi-source ingestion (PDF, Excel, ERP, CSV); CRM/ecommerce/ERP sync; buyer-intent analytics.
- Deployment: "Most teams go live in under 4 hours" and "One line of code, one day" on https://chatsku.com/features/ (read 2026-11-19). Pricing page: free-trial setups are typically same-day; professional implementations take 1-3 business days. Use "one line of code, live in under a day".
- Pricing page https://chatsku.com/chatsku-pricing/ (read 2026-11-19): Subscription starts at a $2,500 one-time setup then from $299 a month, unlimited SKUs, full features (image search, cross-reference, customer groups and tiered pricing, custom branding); Performance Based at 0.75% of revenue ChatSKU generates, no setup or monthly fee; Free Trial with no card or contract, free through the first 3 orders, 6 quotes, 6 leads or 60 days, whichever comes first, setup for up to 10,000 SKUs of structured data, 500 pages of PDFs, 100 pages of flipbooks, 500 pages of other documentation.
- Trial exclusions (same page): image search, customer groups and tiered pricing, ERP/eCommerce/PIM/IMS/WHMS integration, cross-reference, custom branding, analytics and reporting. If trial ends the widget pauses with no charge, and upgrading needs no re-import.
- Caution: the Wonderchat precedent printed no ChatSKU prices ("pages conflict"); the Coveo precedent printed them. This page was consistent today, so printing is permissible, but get the orchestrator's call and re-fetch on publish day.
- Features page does NOT describe quote workflow, customer groups, input formats, languages, analytics or human handoff in the text read today. Those are supported by brand.md and /faq/ (per the 2026-11-11 notes: CSV upload, PDF extraction, quote requests reviewed and sent from a dashboard, group-based discounts). Re-fetch /faq/ before the brief states them.
- Platform pages named on /features/: Magento, BigCommerce, Shopify B2B. No ERP named.

## 4. DO NOT CLAIM

- Any Tidio dollar figure, language count, or "Type II" SOC 2 (sources disagree or lack it).
- That Tidio "cannot" quote, price by customer group or connect to an ERP. Say "not described on the pages we read, 2026-11-19".
- Post 294's Tidio lines as fact: a "hidden Lyro add-on of $39 to $289" and "Lyro draws on support content rather than live catalog data" were not on the pages read. Tidio's pages describe product sync and product recommendations from the store. Also not found: "Text only" search, "Basic chat only" after hours (Tidio's FAQ describes offline-hour routing). Treat these as unverified and recommend correcting 294.
- That ChatSKU has live AI-to-human transfer, multi-channel messaging, a helpdesk, multiple languages, stock checks, named ERP connectors, or 24/7 Tidio-style flows. ChatSKU is not a support helpdesk. State that plainly.
- "One line of code" as unique to ChatSKU. Tidio says the same about installation.
- That ChatSKU replaces the sales team or is "just a chatbot". Never "chatbot" alone.
- Tidio performance stats (75%, 300,000 customers, G2 ratings) as fact; no AI-citation or traffic promises.
- Trial features: customer groups and tiered pricing are paid-plan only.
- Do not claim Tidio is "built only for B2C". Its own wording is "online stores"; it also lists larger-business plans.

## 5. Uniqueness check (all fetched 2026-11-19)

- Blog index: newest are Zipchat (Nov 18) and Aerochat (Nov 17). No Tidio post. Tidio is not mentioned in Zipchat, Aerochat, Wonderchat, ChatGPT-vs-catalog, what-is, or ai-sales-agent posts. Only post 294 names Tidio.
- 294 /best-b2b-catalog-chatbots-2026/ (H2s): Executive summary; Introduction; What makes a B2B catalog chatbot different from a regular chatbot?; How we chose these chatbots; Best B2B catalog chatbots in 2026 (H3 per vendor, including Tidio); How do these B2B catalog chatbots compare?; Who wrote this comparison, and which other tools do buyers ask about?; Which six other tools come up when buyers ask AI assistants?; Where does a rival fit better than ChatSKU?; Which B2B catalog chatbot should you actually pick?; People Also Ask; Conclusion; FAQ. What it says about Tidio: contrast pick, best for B2C or simple catalogs with support tickets and FAQs, strong Shopify and WooCommerce integration, free plan, no RFQ or B2B pricing, add-on $39-$289, table price "Free to $2,999/mo + addon". Accuracy: the direction (support-first, ecommerce) is supported by Tidio's own wording; the add-on price, the "no live catalog data" claim and the Type II claim are not supported by pages read. A $2,999 figure exists only in Tidio's home structured data.
- Sibling posts to avoid copying (H2 skeleton used by Zipchat, Aerochat and Wonderchat): "Is X a support agent or a catalog assistant...", "What does each one need from you to start?", "Who keeps the answers right after launch?", "Can each one handle different prices for different buyers?", "What happens when a buyer asks for a quote?", "Which one is better when the question is not about a product?", "How do ChatSKU and X compare...", "What does each one cost...", "Should you choose X, ChatSKU, or both?". The Tidio post must NOT reuse this skeleton, or the 8-word rule and a near-duplicate with three siblings will trip.
- Other posts: /chatgpt-vs-catalog-chatbot/ H2s: Can ChatGPT answer questions about a B2B catalog?; Does ChatGPT know the price this buyer should pay?; What happens to the answers when your catalog changes?; Will it make up an answer...; Can it turn a question into a quote?; Where does the conversation go?; custom GPTs and file uploads; side-by-side; worth it when ChatGPT costs so little?; When is ChatGPT the right choice?; test both this week. /what-is-a-b2b-catalog-chatbot/ H2s: What is...; Why do B2B catalogs need one?; How does it work?; Who is it for?; What to look for; How is it different from a generic chatbot? (nearest overlap: Tidio is the textbook "generic chatbot"; link, do not repeat). /ai-sales-agent-vs-chatbot-vs-sales-rep/ H2s: difference between AI sales agent, chatbot and rep; side by side; When does a chatbot fall short for a B2B distributor?; What does an AI sales agent do that a chatbot cannot?; Where does a human rep still win?; How much does each cost a distributor?; How do you choose?; What to ask a vendor; mixed model.
- Open angle: no post compares a retail-style support-desk suite (inbox, flows, order actions, store product sync) with a B2B catalog assistant on the question "which team owns the conversation: support or sales?". Also open: a "which buyer are you" decision view, because Tidio's own pages are the retail case, and the honest story is Tidio is often the better pick.

## 6. Proposed angle and outline

Angle: "Who answers the question: support or sales?" Tidio handles order status, returns, FAQs, cart nudges and live chat for online stores. ChatSKU handles product, price-by-customer and quote questions from a B2B catalog. Be explicit that Tidio is the better pick for a store whose load is support and order status, one that wants a published free plan, a shared inbox, WhatsApp and Instagram, Flows and Shopify product cards. ChatSKU fits when the buyer asks "what's my price on 200 of SKU X" and the answer must become a quote request. Suggested format: B (reader questions) is already used heavily by the last four posts, so use Format D (decision playbook) with a different spine than the sibling skeleton: a three-question self-test.

Outline (question-style H2s, answer-first):
1. Executive summary (100-word answer above).
2. Introduction: a scenario with two messages in one inbox, one "where is my order" and one "price for 400 units on account 4471".
3. What are Tidio and ChatSKU, and which job does each do? (entity sentence; one line each)
4. Which questions in your inbox belong to support, and which belong to sales? (the self-test)
5. How do Tidio and ChatSKU compare as of 2026-11-19? (dated table: primary job; built for; what it learns from; catalog handling; product recommendations; quote workflow; customer-group pricing; live chat and inbox; ERP sync; setup time; free way to start; pricing transparency with no Tidio dollars; languages "check current page"; each cell cites "Tidio pages read 2026-11-19" or ChatSKU pages)
6. When is Tidio the better fit? (online store, Shopify or WooCommerce, order and returns questions, flows, shared inbox, published free plan, multichannel)
7. When is ChatSKU the better fit? (B2B catalog in PDF/Excel/CSV, customer groups, quote requests, one line of code, live in under a day)
8. Can you use both? (support to Tidio, catalog and quote questions to ChatSKU; no documented integration, verify with both vendors)
9. What does each one cost and what can you check yourself? (plan names, free plan vs free trial, say pricing pages disagree where relevant)
10. People Also Ask (Is Tidio a B2B tool? Can Tidio build a quote? Does Tidio work with WooCommerce? Does Lyro know my product catalog? Can ChatSKU replace a live chat tool?)
11. Conclusion with CTA to /signup/ or /demo/.
12. FAQ (4-6 plain answers).

External link candidates (max 2; Tidio's own pages): https://www.tidio.com/pricing/ and https://help.tidio.com/hc/en-us/articles/14543666652316-Data-sources-Lyro-s-knowledge-base. Internal candidates: /chatsku-vs-wonderchat/, /chatsku-vs-aerochat/, /chatsku-vs-zipchat/, /best-b2b-catalog-chatbots-2026/, /what-is-a-b2b-catalog-chatbot/, /features/, /ai-sales-assistant-b2b-ecommerce/, /rfq-automation-manufacturers/, /demo/, /signup/ (verify 200 before use).

## 7. Blockers and risks

1. Link rule conflict: MUST-FOLLOW section 6 and checklist say never link to Tidio; section 11b allows naming competitors. The Wonderchat research proposed linking competitor pages. Orchestrator must decide. If no links, cite Tidio facts in prose with dates.
2. brand.md lists Tidio under "do not cite or link"; 11b overrides naming. Social copy should not name Tidio (pattern from earlier posts).
3. Tidio pricing, language count and plan naming conflict across its own pages; the post can only name plans and the free plan.
4. ChatSKU gaps: features page text is thin on quote, customer groups and handoff; re-fetch /faq/ and get owner confirmation of languages and quote-notification wording before drafting.
5. Post 294 carries unsupported Tidio claims; recommend a correction after publish, as done for Zoovu and Algolia.
6. Demand is unmeasured (no Trends or Ahrefs data). Tidio is a well-known brand and "Tidio alternatives" plausibly has volume [unverified]. Never promise citations.
7. [FAQ] page was read only to character 100,000 of 136,654.
8. Tidio is a retail-first product: keep the tone fair, do not imply it fails at B2B; say its pages do not describe B2B quote features.
