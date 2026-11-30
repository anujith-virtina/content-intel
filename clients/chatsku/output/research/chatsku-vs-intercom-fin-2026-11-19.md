---
title: "Research notes: ChatSKU vs Intercom Fin"
client: chatsku
date: 2026-11-19
topic: ChatSKU vs Intercom Fin, a per-outcome support AI agent versus a B2B catalog and quote assistant
audience: B2B manufacturers, distributors and wholesalers choosing an AI assistant for their website
stage: research
slug: chatsku-vs-intercom-fin
---

Method: every Fin or Intercom page below was opened on 2026-11-19 through a page-to-text extractor, so wording is the extractor's rendering. Re-check exact strings in a browser before any quote goes in a draft. "Not found on the pages read" is never a "no". Rules read: chatsku MUST-FOLLOW-RULES.md (incl. 11b, section 6 link rule), brand.md, voice.md, audience.md, blog-standard-seo-aeo-geo-aio.md, the Tidio research and brief, and the memory notes named in the task.

## 0. Choice and why

**Chosen: ChatSKU vs Intercom Fin (Fin by Intercom, fin.ai).**

Why Fin over the other candidates:
- Clearest contrast for a B2B catalog buyer. Fin is the best-known support AI agent, sold as a per-outcome service. It is different enough from Tidio (retail support suite) because its commercial model is the story: Fin bills per outcome (from $0.99), ChatSKU's Performance Based plan bills a share of revenue ChatSKU generates (0.75%). Two outcome-priced tools, two different definitions of "outcome": a closed support conversation versus revenue.
- Enough public info from its own site: pricing page, outcomes definition article, FAQs, document-upload docs, three product pages (Service, Ecommerce, Sales). Everything needed was readable today.
- Real buyer overlap: B2B firms already on Intercom or being pitched Fin ask "can Fin answer my catalog and price questions?". Fin's own pages say it can ingest PDFs and connect to systems via API/MCP, so the question is fair.
- Fin for Sales (qualification, meeting booking) is the nearest overlap with ChatSKU's lead capture, and the pages show where it stops (no quote step described), which gives an honest, checkable contrast.
- Distinct from the 12 done posts and from Tidio: Tidio post = "support or sales inbox". Fin post = "what counts as a result, and who pays when it does".

Why not the others (short): Klevu, Doofinder, Searchspring, Bloomreach, Lucidworks, Unbxd are search/merch tools and would repeat Algolia and Coveo. Gorgias is a Shopify support desk, a near repeat of Tidio. Zendesk AI agents and Ada are support again (Fin covers the category). Salesforce Agentforce is enterprise platform, poor fit for a $1M-$50M B2B audience. Sana Commerce is an ERP-connected B2B commerce platform (different category, not an assistant). Chatbase and Drift/Salesloft thin on verifiable catalog contrast. Fin is the strongest single pick.

Product fit check (feedback_topic_must_fit_product): owned themes served: 2 (quote workflow), 3 (customer-group pricing), 4 (catalog-to-chat without a rebuild). Capability that answers the reader's problem: quote request from a catalog conversation plus customer groups on paid plans. Fit is medium-high. Risk: it is the second support-platform comparison in a day; the fence in section 7 keeps the angle different.

## 1. Ten LLM-style question variants (what buyers type into ChatGPT, Claude, Perplexity)

1. What is the difference between Intercom Fin and ChatSKU?
2. Can Intercom Fin answer questions about a B2B product catalog?
3. Is Intercom Fin good for manufacturers and distributors?
4. Does Intercom Fin create quotes or handle RFQs?
5. How much does Intercom Fin cost per resolution, and what counts as one?
6. Is there an Intercom Fin alternative for B2B catalogs and quotes?
7. Can Fin show different prices to different customer groups?
8. Can I upload a PDF or Excel catalog to Intercom Fin?
9. Is per-resolution pricing or a share-of-revenue plan better for a B2B distributor?
10. Can I use Intercom Fin and ChatSKU together?

## 2. Quick Answer (72 words, liftable)

Intercom's Fin is an AI customer-service agent that resolves support conversations and bills from $0.99 per outcome. ChatSKU is an AI catalog assistant that answers B2B buyers' product questions from a catalog and turns them into quote requests. Choose Fin when support tickets, order actions and a helpdesk are the load. Choose ChatSKU when buyers ask for account prices and quotes. Fin facts were checked on Fin's own pages on 19 November 2026.

Entity sentence (reuse verbatim in the Executive Summary): ChatSKU is an AI assistant that answers B2B buyers' product questions from a company's catalog and turns those conversations into quote requests for the sales team.

## 3. Key Takeaways (3-5, bold lead phrase)

- **Different jobs.** Fin resolves customer-service conversations. ChatSKU answers catalog and price questions and starts the quote request.
- **Different meaning of "result".** Fin bills when a conversation ends without more help being asked. ChatSKU's Performance Based plan bills 0.75% of revenue ChatSKU generates.
- **Catalog handling differs.** Fin ingests PDF and DOCX documents, public URLs and snippets. Its pages do not describe a SKU-level catalog outside Shopify. ChatSKU reads CSV and PDF catalogs.
- **Fin is the better pick for support.** Order actions, helpdesk handoff, many channels and Shopify product discovery are documented on Fin's pages.
- **Quotes and group prices are not described on the Fin pages read.** Ask Intercom. Confirm in writing.

## 4. Verified Fin / Intercom fact bank (all pages opened 2026-11-19)

Source codes: [PR] https://fin.ai/pricing | [IP] https://www.intercom.com/pricing | [HOME] https://fin.ai | [ECOM] https://fin.ai/ecommerce (search shows canonical fin.ai/solutions/ecommerce) | [SALES] https://fin.ai/sales | [SVC] https://fin.ai/service | [OUT] https://www.intercom.com/help/en/articles/8205718-fin-ai-agent-outcomes | [FAQ] https://www.intercom.com/help/en/articles/7837535-fin-faqs | [DOC] https://fin.ai/help/en/articles/13975760-upload-and-manage-documents | [SEARCH] a search summary of help-center content sources (not a page I opened; do not cite).

1. What it is. [HOME] "AI customer agent" from Fin.ai, built on Intercom, handling customer conversations and tasks across the journey. Products: Fin for Service, Fin for Ecommerce, Fin for Sales. Sold alongside Intercom helpdesk; also works with Salesforce, Zendesk, HubSpot, Freshdesk via "Fin for Platforms" ([HOME], [SVC], [FAQ]).
2. Who it is for, its words. [HOME] lists 12,000+ brands across software, retail and ecommerce, gaming, regulated industries and large enterprises. [ECOM] testimonials are consumer brands. The word "B2B" is not used on [SALES]; [ECOM] and [SVC] do not address B2B, wholesale or business accounts. Say "B2B catalog use is not described on the pages read".
3. Outcome pricing. [PR] and [OUT] agree: $0.99 per outcome for resolution, procedure handoff, disqualification and self-serve routing; qualification is $9.99 ([OUT] only; Fin for Sales). Charged at most once per conversation. Not billed if the customer asks for a human, Fin escalates under workspace rules, a procedure fails, or the conversation is spam.
4. What counts as a resolution. [OUT]: confirmed (customer says thanks or that it helped) or assumed (customer leaves without asking more). Both billed. If the customer returns to the same conversation, even in a later period, the resolution is deducted. A reply to a greeting does not count. [OUT] does not state the inactivity timeout.
5. Minimum, conflict. [PR] FAQ lists a $49 a month minimum including 50 outcomes for existing helpdesks, but the pricing page body does not mention it; [IP] says "a minimum monthly commitment applies (50 outcomes as an example)"; [FAQ] gives no per-resolution price or minimum. SAFE: "from $0.99 per outcome, with a monthly minimum that Intercom's pages describe differently". Do not print $49.
6. Seat prices, conflict. [PR] shows helpdesk seats at $19 per seat per month; [IP] shows $19 Essential (listed at $29 before a "save 35%" offer for new customers), Advanced $85, Expert $132. Billing basis (annual vs monthly) not stated. Fin works with an existing helpdesk with no seat cost, but Intercom's own helpdesk needs a seat. NO seat dollars printed.
7. Free trial. [PR], [IP], [FAQ]: 14 days; [PR] and [IP] FAQ say no credit card; [FAQ] says the trial starts when Fin is set live, and Fin pauses after the trial ends. Early Stage program members do not get the standard trial.
8. Add-ons ([PR], [IP]): Copilot, Pro, Proactive Support Plus, Fin Voice ($1.99 per voice outcome, via sales). Name add-ons only, no dollars.
9. What Fin answers from. [FAQ]: Intercom public articles, uploaded documents (PDF), snippets, public URLs (weekly sync), and connected sources (Zendesk, Salesforce, Guru, Confluence, Notion, Box). Up to 100 external sources. Fin cannot read image ALT text. [HOME] says Fin is trained on policies and procedures and uses customer history.
10. Document upload limits. [DOC]: PDF and DOCX only stated. The article does not mention CSV or XLSX (so "not described on the page read"). Text-based files only (selectable text). Max 100 MB per document, 100 uploaded documents per workspace. Multi-column layouts not supported. Tables readable. Text typically available within about 10 minutes. Many printed catalogs are multi-column; state the fact fairly and let the reader check their own file.
11. Catalog and commerce. [ECOM]: Fin for Ecommerce handles discovery, recommendations, checkout guidance and post-purchase support. It uses Shopify variants, pricing, availability and browsing context, with controls by collection, tag or custom field. SHOPIFY ONLY: the page says it is not available for WooCommerce, Magento, BigCommerce or custom storefronts, and it requires Intercom. Fin for Service is the alternative for other platforms, connecting via no-code connectors. No B2B, quote or pricing content on [ECOM].
12. Actions. [SVC], [ECOM], [HOME]: refunds, cancellations, account changes, returns, exchanges, order tracking through MCP and API data connectors (Stripe, Shopify, Linear named). Procedures combine plain-language instructions with deterministic controls; approvals can pause for a teammate.
13. Fin for Sales. [SALES]: engages inbound visitors, answers pricing and plan questions from your content, qualifies leads against criteria you set (company size, industry, budget, region), books meetings via Calendly or Chili Piper, routes to a rep, trial or self-serve flow, syncs to Salesforce, HubSpot, Marketo. Quote creation or sending is not described. No catalog features. FAQ says no automated email follow-up sequences after qualification. Inbound only.
14. Human handoff. [HOME], [SVC]: hands off with full context to Intercom or a connected helpdesk; can pause for approval.
15. Channels. [FAQ]: Messenger (web, iOS, Android), email, WhatsApp, SMS, Facebook, Instagram. [SVC] adds voice, Slack, API, live chat.
16. Languages, soft conflict. [SVC], [ECOM], [HOME]: 45+ or "dozens"; [FAQ] lists 46 entries. Do not print a count; say "dozens of languages, per Fin's pages".
17. Setup. [HOME]: live with any helpdesk in under an hour; [SVC] says "in days" with deployment "within hours, not weeks" when content is ready. Vendor claims. Do not treat as unique to ChatSKU either way.
18. Security. [HOME]: SOC 2, ISO 27001, ISO 42001, HIPAA claimed, SSO, US/EU/AU hosting. [FAQ]: AU-hosted processing currently US-based. Do not print; not relevant to the thesis.
19. Self-reported stats (label as Fin claims, never reuse): 76% average resolution rate, 12,000+ customers, about 2 million weekly resolutions, 90% G2 satisfaction, 99.8% SLA, Apex 2.0 gains. None are B2B catalog results.

### Independent and complicating views (search summaries, not pages I opened; cite only after opening)
- A CommsAdvisor piece on DestinationCRM argues the assumed-resolution rule rewards conversations ending, with both types billed at 99 cents. Also a G2 user review that costs are hard to predict at volume. Both flagged by a search summary; I did not open them. [unverified] Use only after the orchestrator opens and reads the pages.
- eesel AI and Gleap criticism of Fin pricing comes from vendors that sell competing flat-rate tools. Do not use as evidence.
- Intercom's own Chargebee and Stripe case studies discuss the value-based pricing model and early buyer unease. Not opened. [unverified]
- Net: no independent audit of Fin's billing was found. The post should describe the billing rule from Intercom's own article and invite the reader to ask for a sample month, not argue it is unfair.

## 5. Verified ChatSKU facts (chatsku.com pages opened 2026-11-19)

Pages: /faq/, /chatsku-pricing/, /features/, plus brand.md.

- Positioning (brand.md): turns PDFs, Excel and ERP exports into a 24/7 AI catalog assistant that answers buyer questions, builds quotes, captures leads, no site rebuild; customer groups and tiered pricing; quote/RFQ workflows; multi-source ingestion; CRM/ecommerce/ERP sync; buyer-intent analytics.
- /faq/: products added by CSV upload (flexible column mapping, images by URL), PDF upload, or manual entry; can pull from an HTML product listing or sync an existing platform or ERP; "Customers browse products through the AI chat, add items to their quote, and submit a request"; quotes appear in the dashboard to review, apply pricing or discounts, add notes and send back; quotes export to CSV; customer groups with percentage or fixed discounts; any site that allows custom HTML works (WordPress, Shopify, Wix, Squarespace, Webflow, custom); "Most businesses go live the same day"; no long-term contracts or cancellation fees; direct support team access.
- /faq/ does NOT describe live AI-to-human handoff, languages, analytics or order status.
- /features/: "Most teams go live in under 4 hours", "One line of code, one day"; Magento, BigCommerce and Shopify B2B pages exist.
- /chatsku-pricing/ (read 2026-11-19): Subscription $2,500 one-time setup then from $299 a month, unlimited SKUs, full features including custom branding, analytics and reporting, priority support, success manager; Performance Based 0.75% of ChatSKU revenue, no setup or monthly fee, same features; Free Trial, no card or contract, free through the first 3 orders, 6 quotes, 6 leads or 60 days, whichever first; setup for up to 10,000 SKUs, 500 pages of PDFs, 100 pages of flipbooks, 500 pages of other documentation. Trial excludes image search, customer groups and tiered pricing, ERP/eCommerce/PIM/IMS/WHMS integration, cross-reference, custom branding, analytics and reporting. After the trial the widget pauses with no charge, and catalog data carries over.
- CONFLICT inside ChatSKU's own pages: /faq/ says "Every plan is custom"; /chatsku-pricing/ prints figures. Same split existed for the Wonderchat precedent. Orchestrator decides: print only the pricing-page figures, dated, or print none. This post's best angle (outcome pricing) needs the 0.75% line, so print only the 0.75% and "free trial" lines and re-fetch on publish day.
- /chatsku-pricing/ also lists "international language support" and "natural language and voice search" as trial inclusions, which conflicts with the Tidio fence (no language or voice claims). Not stated on /faq/ or /features/. DO NOT CLAIM without owner confirmation.
- Pricing page footnote note: the 10,000 SKU footnote reads unclear on "structured data formats only". Avoid detailing it.
- "Performance Based" is ChatSKU's own plan name for 0.75% of revenue ChatSKU generates. How ChatSKU attributes revenue is not described on pages read. Do not explain attribution. Do not say "pay only when you win" or "risk-free". Say what the page says.

## 6. DO NOT CLAIM / blocked

Blocked or unreadable: none blocked outright. [SEARCH]-only items (G2 review, DestinationCRM, eesel, Gleap, Chargebee, Stripe) were not opened. Fin's "learn" comparison pages (fin.ai/learn/...) are marketing and frame competitors; not used. fin.ai/pricing structure shows the $49 minimum only inside an FAQ, so treat it as unreconciled.

DO NOT CLAIM:
- Any Fin or Intercom seat price, $49 minimum, add-on price, language count, resolution rate (76%), customer counts or G2 score. Only $0.99 and $9.99 are two-source verified, and $9.99 is one source ([OUT]); safest is $0.99 only.
- That Fin "cannot" quote, do group pricing or read a catalog. Use: "not described on the pages we read, 19 November 2026. Ask Intercom."
- That per-resolution pricing is expensive, unpredictable, or unfair. No independent audit was found. Never imply a total cost, or compare $0.99 to ChatSKU's 0.75% by arithmetic.
- Post 294's Intercom lines as fact: "no SKU-level inventory logic", "no tiered-pricing layer, no RFQ engine", "no voice or image search", "no after-hours lead capture", "built to resolve tickets and deflect volume", "like asking a receptionist to run the warehouse". Fin's pages describe 24/7 operation, procedures and Shopify variants and availability. Treat the 294 lines as unverified and recommend a correction after publish.
- That Fin is "just a chatbot", "legacy", "B2C only". Fin's wording is customer agent for brands across many sectors including large enterprises.
- That ChatSKU has live human handoff, order lookup, helpdesk, multichannel (WhatsApp, SMS), languages, voice or image search (voice and languages appear only on the pricing page), named ERP connectors, stock checks, auto-sent quotes, notifications, analytics figures.
- That ChatSKU replaces the sales team or Fin, or that they integrate.
- "One line of code" as unique. Fin claims setup in under an hour on an existing helpdesk.
- That ChatSKU revenue attribution is "proven" or promise any revenue outcome. No stat on how much revenue ChatSKU generates.
- Any AI-citation, traffic or ranking promise.
- Baymard 48% and any stat from the discipline-fence list. This post needs no external stats.

## 7. Uniqueness and fences (checked 2026-11-19)

- Blog index (page 1 and 2 read): newest are Tidio (Nov 19), Zipchat (18), Aerochat (17), Coveo (13), Constructor (12), Wonderchat (11), Algolia (10), Distro (9), Zoovu (6), HumCommerce (5). No Intercom or Fin post. Page 2 titles show no Fin or Intercom subject. Only post 294 names Intercom, in one paragraph with unsupported claims; Fin is not named there.
- Per-resolution or outcome pricing is not covered anywhere (294 describes usage and monthly fees only). Open.
- FENCE vs Tidio post (4421 /chatsku-vs-tidio/): do not reuse "support or sales", "two messages in one inbox", the three questions (bought or not, depends on who asks, ticket or quote), the Tidio H2 skeleton. Also do not reuse H2 skeleton shared by Zipchat, Aerochat and Wonderchat ("what does each one need from you to start", "keeps the answers right", "choose X, ChatSKU, or both").
- Fence vs Coveo (size, bottleneck, effort), Algolia (three "When does X alone fit?" H3s), Distro (Gate 1 to 4), 4090 (30-day test), ChatGPT-vs-catalog (can it answer, price for this buyer, catalog changes).
- Closest content overlap: /what-is-a-b2b-catalog-chatbot/ ("how is it different from a generic chatbot") and /ai-sales-agent-vs-chatbot-vs-sales-rep/ (cost for a distributor). Link, do not repeat.
- Format check: Tidio was D, Coveo B. Suggested Format A is unused and Format F is unsuitable. Recommend **Format C-like is wrong (listicle opinions)**; better **Format A (standard explanatory) with an "outcome" spine** or Format B if the analyzer wants LLM-question H2s. My recommendation: **Format A** with question H2s, spine = "What is the outcome you are paying for?". Analyzer to confirm against recent rotation (B 5 of last 8, D 2: Distro, Tidio).
- Social copy and images must not name Intercom or Fin (per precedent).

## 8. Where Fin is the better choice (honesty section, must be in the post)

- You are on Shopify and want a shopper-facing agent with variants, availability, returns and order tracking in one chat ([ECOM]).
- Most volume is support: refunds, cancellations, account changes, order tracking, with approvals and procedures ([SVC]).
- You already run Intercom, Salesforce, Zendesk, HubSpot or Freshdesk and want an agent on top of it with handoff and full context ([HOME], [SVC]).
- You want many channels (email, WhatsApp, SMS, voice) and dozens of languages ([FAQ], [SVC]).
- You want lead qualification and meeting booking against your own criteria, synced to Salesforce or HubSpot ([SALES]).
- You prefer to pay per outcome with spending limits and alerts ([PR]).
- You want a 14-day trial with no card ([PR]).

Where ChatSKU is the better choice: catalog in CSV, Excel-style or PDF (including multi-column layouts is NOT claimed), buyers who ask for account-specific prices, quote requests the team reviews, adjusts and sends from a dashboard, no Shopify-only limit (any custom HTML site), live the same day. State plainly that ChatSKU is not a support helpdesk.

## 9. Comparison table (header: # | Criterion | Fin (Intercom) | ChatSKU | Source and date)

| # | Criterion | Fin by Intercom | ChatSKU | Source and date |
|---|---|---|---|---|
| 1 | Core job | Customer-service agent that resolves conversations and takes actions | Catalog assistant that answers buyer questions and starts the quote request | Fin home and service pages. ChatSKU brand description. 19 Nov 2026 |
| 2 | Billing unit | From $0.99 per outcome, at most once per conversation | Plan-based: subscription, 0.75% of revenue ChatSKU generates, or free trial | Fin pricing page. chatsku.com pricing page. 19 Nov 2026 |
| 3 | What counts as the result | Customer confirms help, or leaves without asking more. Both billed | Not a per-conversation unit. Performance Based plan counts revenue ChatSKU generates | Fin outcomes article. chatsku.com pricing page. 19 Nov 2026 |
| 4 | Learns from | Help articles, uploaded PDF and DOCX, snippets, public URLs, connected tools | CSV and PDF catalog upload, manual entry, HTML listing, platform or ERP sync | Fin FAQ and upload article. chatsku.com FAQ. 19 Nov 2026 |
| 5 | Catalog use | Shopify product discovery in Fin for Ecommerce. Other platforms use Fin for Service | Catalog questions on any site that allows custom HTML | Fin ecommerce page. chatsku.com FAQ. 19 Nov 2026 |
| 6 | Quote step | A quote workflow is not described on the pages read. Ask Intercom | Buyer adds items and submits. You review, price, note and send | Fin pages read. chatsku.com FAQ. 19 Nov 2026 |
| 7 | Per-buyer prices | Customer-group price lists are not described on the pages read | Customer groups with percent or fixed discounts on paid plans. Not in the free trial | Fin pages read. chatsku.com pricing page. 19 Nov 2026 |
| 8 | Order and account actions | Refunds, returns, tracking and account changes through connectors | Not described on the ChatSKU pages read. Not a support helpdesk | Fin service page. chatsku.com. 19 Nov 2026 |
| 9 | Handoff and channels | Hands off to a human with context. Email, WhatsApp, SMS, voice and more | Quote requests go to your dashboard. No live handoff described | Fin home page and FAQ. chatsku.com FAQ. 19 Nov 2026 |
| 10 | Free way to start | 14-day trial, no card | Free trial, no card, limited by orders, quotes, leads or 60 days | Fin pricing page. chatsku.com pricing page. 19 Nov 2026 |

Notes: no seat prices, minimum, language counts or resolution rates. Fin cells say "not described on the pages read". Row 9 ChatSKU cell is a scope statement, not an inferred gap. Date line above the table: "Checked 19 November 2026."

## 10. Outline (question H2s, answer first). Format A recommended

1. H1: ChatSKU vs Intercom Fin: which one is paid for the result your buyers need? (analyzer may shorten)
2. Executive Summary: Quick Answer (72 words) + entity sentence + honesty line + dated line.
3. Key Takeaways (5 bullets above).
4. Introduction: scene. A distributor owner reads a Fin pricing page that says you only pay when Fin resolves a conversation, and her ChatSKU free trial notice says the first 3 orders, 6 quotes or 6 leads are free. Both pay for results. Are they the same result? (mark illustrative). Define SKU, RFQ, ERP in three short sentences. Link /ai-sales-assistant-b2b-ecommerce/.
5. H2: What is Intercom Fin, and what is ChatSKU?
6. H2: What does "a result" mean on Fin's bill and on ChatSKU's? (assumed vs confirmed resolution; $0.99 once per conversation; ChatSKU performance plan 0.75% of revenue it generates; no arithmetic; ask for a sample month)
7. H2: Can Fin read a B2B catalog? (PDF and DOCX, 100 docs, 100 MB, text-based, no multi-column, CSV and XLSX not described; Shopify-only Ecommerce agent; ChatSKU CSV, PDF, HTML listing, platform sync)
8. H2: What happens when a buyer asks for a price or a quote? (Fin Sales: qualify, book meeting; quote not described; ChatSKU quote dashboard; customer groups paid plans only, not in trial)
9. H2: How do the two compare on 10 criteria? (dated table). Link /chatsku-vs-tidio/ after the table as the other support-platform comparison (one sentence).
10. H2: When is Fin the better fit? (section 8 list)
11. H2: When is ChatSKU the better fit? (catalog in files, account prices, quote requests, any custom-HTML site, same-day go-live as ChatSKU claim). Link /features/.
12. H2: Can you run both? (verified answer: pages do not describe an integration; confirm placement and handoff with both vendors)
13. H2: What can you check yourself before you sign? (checklist, genuinely list-shaped): ask Intercom for a sample month on your own volume, how assumed resolutions are reported, whether your catalog file loads, quote and group-price demo, written terms. Link /chatsku-pricing/ in this H2 only.
14. People Also Ask (4): Is Intercom Fin a B2B tool? Does Fin work with WooCommerce or Magento? Can Fin send a quote? Is per-resolution pricing cheaper than a flat plan?
15. Conclusion with centered white heading, #e94560 button to /demo/ (no inline links). Per feedback_chatsku_conclusion_faq_match_latest.
16. FAQ (7): How is Fin different from ChatSKU in one sentence? Is Fin a good fit for a B2B distributor? What counts as a resolution on Fin? What should I ask Intercom before I sign? What does ChatSKU need to start? Where does a ChatSKU quote request go? When is Fin the better fit?
17. Author/reviewer box, Published 19 November 2026, Updated line.

## 11. Internal links (all live; the extractor returned page content for each on 2026-11-19, HTTP status not reported; orchestrator confirms 200 with no 301 via curl or REST with a browser User-Agent)

Money and tool pages:
- https://chatsku.com/ai-sales-assistant-b2b-ecommerce/ (H1 read: "Your store has the cart. What it needs is an eCommerce sales assistant.")
- https://chatsku.com/features/
- https://chatsku.com/chatsku-pricing/
- https://chatsku.com/demo/ (H1 "See ChatSKU in action")
- https://chatsku.com/signup/ (H1 "Start selling in minutes"; MUST-FOLLOW lists it as valid)
- https://chatsku.com/roi-calculator/ (not re-fetched; listed verified in MUST-FOLLOW)

Blog posts (min 2):
- https://chatsku.com/chatsku-vs-tidio/ (live, Nov 19)
- https://chatsku.com/chatsku-vs-wonderchat/ (live, Nov 11)
- https://chatsku.com/chatsku-vs-zipchat/ (live, Nov 18)
- https://chatsku.com/chatsku-vs-aerochat/ (live, Nov 17)
- https://chatsku.com/chatsku-vs-coveo/ (live, Nov 13)
- https://chatsku.com/rfq-automation-manufacturers/ (H1 "What Is RFQ Automation and Why Dallas Manufacturers Need It Now")
- https://chatsku.com/what-is-a-b2b-catalog-chatbot/
- https://chatsku.com/ai-sales-agent-vs-chatbot-vs-sales-rep/ (live, on blog page 2)
- https://chatsku.com/who-b2b-catalog-assistant-is-built-for/ (live, on blog page 2; fits the "who should skip it" honesty)
- https://chatsku.com/chatgpt-vs-catalog-chatbot/ (live)

Do NOT link: /best-b2b-catalog-chatbots-2026/ (294, carries unsupported Intercom lines), /pricing/ (301). External: zero links to intercom.com, fin.ai or help pages (MUST-FOLLOW section 6 "never link to competitor tools"; same call as Tidio). If the orchestrator wants citations, name the Intercom page in text with the date.

## 12. Suggested title, slug, meta

- H1 (recommended): ChatSKU vs Intercom Fin: which one is paid for the result your B2B buyers need?
- Alternate: ChatSKU vs Intercom Fin: support resolutions or B2B quotes?
- Slug: `chatsku-vs-intercom-fin` (primary keyword "intercom fin" plus "chatsku vs")
- Meta title (<=60): `ChatSKU vs Intercom Fin: resolutions or quotes? | ChatSKU` (56 chars, recount in build)
- Meta description (150-160, recount with len()): `ChatSKU vs Intercom Fin for B2B catalogs: per-outcome support pricing vs quote requests. Fin facts checked 19 November 2026. See where each one fits.` (recount)

## 13. Image plan hint (ChatSKU style: dark navy, section-literal, no logos, no names)
Featured: distributor manager at a navy-lit desk, laptop showing a pricing line and a quote request; words inside the central 80% (2.6:1 source). Body images show the section mechanic: a quote request dashboard (Review, Adjust, Send); a support agent screen with Track order; a person comparing two printed bills. No Fin or Intercom names on screens.

## 14. Risks and owner decisions

1. Link rule: brand.md and MUST-FOLLOW section 6 say never link competitors; 11b allows naming. Recommend no external links.
2. ChatSKU pricing conflict: /faq/ "Every plan is custom" vs printed prices. Decide to print only the 0.75% and trial lines, or none. Re-fetch on publish day.
3. ChatSKU pricing page lists "international language support" and "voice search" in the trial. Not repeated on /faq/ or /features/. Get owner confirmation or leave out.
4. Fin $49 minimum and seat prices conflict across Fin pages; not printed.
5. Independent critics of assumed-resolution billing exist only as search summaries; unopened. Keep the post to Intercom's own definition unless the orchestrator opens them.
6. Post 294 carries unsupported Intercom claims; recommend correction after publish.
7. Second support-platform vs post in one day; the outcome-pricing spine keeps it distinct from the Tidio post (4421). Demand unmeasured; "Intercom Fin alternatives" plausibly has volume [unverified]. Never promise citations.
8. Fin pages read via extractor; re-check exact phrases in a browser. /faq/ and pricing page extractions flagged internal discrepancies (priority support in trial).
9. Link status codes could not be read; page content returned for all.
