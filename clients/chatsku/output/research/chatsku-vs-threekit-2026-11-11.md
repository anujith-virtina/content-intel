---
title: Research notes, ChatSKU vs Threekit for configurable B2B catalogs
client: chatsku
date: 2026-11-11
topic: ChatSKU vs Threekit, which tool fits a manufacturer or distributor with a complex or configurable catalog
audience: B2B manufacturers and distributors with complex or configurable catalogs (owners, sales managers, ecommerce managers)
stage: research
slug: chatsku-vs-threekit
---

# Research notes: ChatSKU vs Threekit (all Threekit pages read 2026-11-11)

Method. Every Threekit page was fetched on 2026-11-11 through a page-to-text extractor, so wording is the extractor's rendering. Quoted fragments are each under 15 words. Re-check exact strings in a browser before any quote goes into a draft. Labels: [THREEKIT] = Threekit's own page; [VENDOR CLAIM] = their number, not verified; [NOT PUBLISHED] = the page does not say; [SEARCH SNIPPET] = seen only in a search result, not opened (do not rely on it).

Rules read: chatsku MUST-FOLLOW-RULES.md (incl. 11b), brand.md, voice.md, audience.md, chatsku-vs-competitor-2026-11-05.md (row 5), chatsku-vs-algolia and chatsku-vs-distro research, plus draft heading lists for Zoovu, build-or-buy and Algolia.

## 0. Biggest finding: Threekit has repositioned, and the brief's framing needs updating

The user brief describes Threekit as a "product-configuration and visual guided-selling platform (2D/3D/AR)". Threekit's current home page (2026-11-11) calls itself "The AI-Native CPQ Built for Manufacturers" (CPQ = configure, price, quote). Its platform, Needs Analysis, Configure and Sales Agent pages do NOT mention 3D, 2D or AR. The 3D/AR claims appear only in older blog posts (Apr 22, 2026 roundup; Oct 5, 2026 visual CPQ post). So the safe entity sentence is: Threekit sells an AI-native CPQ platform for manufacturers (needs analysis, configuration, pricing, quoting, handoff), with a website agent for lead capture, and its blog also describes 3D/AR visualization. Do not lead with "visual configurator" as if it were the current main product.

## 1. Threekit facts (own pages only)

### 1.1 What Threekit is [THREEKIT]
- Home, https://www.threekit.com/ (2026-11-11). Headline "The AI-Native CPQ Built for Manufacturers." Says it comes from the team behind Oracle CPQ and Salesforce CPQ. Modules: Needs Analysis, Configure, Price, Quote, Handoff. Use cases: Website Lead Agent (footer: Website Quoting), Dealer Portal, Sales Team Agent (footer: Sales Desk), Replace Your CPQ, Alongside Your CPQ.
- Platform overview, https://www.threekit.com/platform (2026-11-11): "AI-native CPQ for manufacturers"; supports sales teams, dealers and website visitors in one platform. Implementation time and customer inputs: [NOT PUBLISHED] on this page.
- Customer segments (home page): sales teams, dealer networks, website visitors. Industries listed: Doors & Windows, Machinery & Equipment, Millwork, Commercial Equipment, Medical & Dental, Plumbing & Bath. Home page also lists "Trusted by 150+ manufacturers" [VENDOR CLAIM] plus company figures (over 1,000 enterprise implementations, ISO 27001, 99.8% uptime SLA, $65M raised). Do not reuse the counts as facts about this comparison; at most "Threekit says 150+ manufacturers".

### 1.2 Needs Analysis (guided selling) [THREEKIT]
- https://www.threekit.com/platform/needs-analysis (2026-11-11). Starts from the customer's requirement rather than a known part number; asks questions that remove the most options first; ends with one valid configuration that moves into pricing, with a record of the answers. Customer inputs: typed description, voice note, photo of the opening, or spec sheet.
- Needs from your team: "product fitment rules" supplied by you. No other data or asset requirements listed. Integrations and deployment time [NOT PUBLISHED] on this page.
- Page cites a survey dated 14 September 2026 (attributed to Winsby): 24 of 52 dealer reps said choosing the right product is the hardest part of quoting. Third-party-attributed; skip.

### 1.3 Configure [THREEKIT]
- https://www.threekit.com/platform/configure (2026-11-11). Guides reps and dealers through compatible options; updates dependent choices when size, material or component changes; "Your rules validate the configuration before it becomes a quote." One rule set across website, dealer portal and sales team. Targets "Thousands of valid permutations." Outputs a resolved configuration feeding pricing, quoting and handoff, plus quote PDF and structured JSON payload.
- 2D/3D/AR: not mentioned on this page. How rules are authored: [NOT PUBLISHED]. Integrations: none named.

### 1.4 Price and Quote [THREEKIT]
- https://www.threekit.com/platform/price (2026-11-11). Applies your pricing logic to the exact build; rules run in an explicit order; role-based visibility so dealer cost, margin and price book can be hidden from some users. Volume pricing, rebates, entitlements, contract pricing and subscription pricing "remain in the system that manages them today." No ERP named on the page.
- https://www.threekit.com/platform/quote (2026-11-11). Quote PDF plus structured payload; branding applied; quotes can be shared, locked and revised. "Integration handoff is scoped separately." Custom proposal sections, cover letters, terms and approval routing "require a separate scope review."

### 1.5 Handoff [THREEKIT]
- https://www.threekit.com/platform/handoff (2026-11-11). Carries the finished configuration to the systems that process orders. Platform page says export as JSON or XML; handoff page body shows JSON and a quote PDF. "Your team or integrator builds the receiving connection." No ERP, CPQ, PIM or ecommerce system is named on this page.

### 1.6 Sales Agent page and the time-to-live conflict [THREEKIT]
- https://www.threekit.com/sales-agent (2026-11-11). An AI sales agent that gives reps and dealers product knowledge to configure, price and quote in meetings, dealer portals and the field. Says the Web Agent is "deployed on your website in 8 weeks." Also a "Start a 90 Day Pilot" button with no scope or terms given.
- Needs from your team (page): your product catalog; pricing, discount and approval logic; accessory, add-on and bundle relationships; specs, compatibility, lead times, alternatives. Format and effort not stated. No integrations named; says "No Rip-and-Replace." Does not mention 3D.
- CONFLICT inside Threekit's own pages: Sales Agent page says 8 weeks (web agent); blog posts and the demo page say 90 days; Apr 21 blog says "Most manufacturers are live within 90 days." State both as vendor statements, do not average them or rank against ChatSKU.

### 1.7 The AI agent blog post (the source in the earlier fact base)
https://www.threekit.com/blog/10-ai-agent-workflows-for-complex-b2b-catalogs, dated June 17, 2026, author Marc Uible, VP of AI (page-stated), fetched 2026-11-11.
- Describes a website-based AI agent for B2B manufacturers with complex configurable catalogs: learns the catalog and business rules, asks buyers questions, guides them to a fitting configuration, passes qualified leads with product context to dealers.
- Ten workflows named: Intent-to-Lead, Natural Language Discovery, Photo-to-Configuration, Bundle Builder, Qualification Agent, Dealer Routing, Self-Service Configuration, Proposal Generation, Inventory-Aware Recommendation, Multi-Persona Experience.
- Data and rules it says the agent needs: accurate product attribute data; configuration rules and compatibility data; pricing logic and margin rules; product images (possibly a training dataset) for photo matching; dealer territory and capability data for routing; real-time inventory data; audience rules for persona detection.
- Product data "doesn't need cleanup first": page says the AI reads PDFs, spreadsheets and databases. Short quote candidate: "Threekit's AI reads your data regardless of format" (extractor rendering; confirm).
- Integrations: says it "sits in front of your existing CPQ, ERP, PIM, and commerce systems"; existing systems remain source of record. Also mentions dealer portals and order-entry systems.
- Time to launch: "live in 90 days". Pricing: not stated.
- Vendor claims on page, DO NOT REUSE: Andersen "95%+" lead increase, "up to 60%" shorter selection time, a Gartner 67% figure, 150+ manufacturers live.
- Note: this post's Intent-to-Lead, Dealer Routing and Proposal Generation workflows describe a channel (dealers) ChatSKU does not address. Mention as scope, not as a gap.

### 1.8 Blogs on 3D and visual selling [THREEKIT]
- https://www.threekit.com/blog/best-visual-cpq-platforms-for-dealer-sales-in-2026 (dated Oct 5, 2026): describes "photorealistic 3D configuration", AR to place a configured product in a physical space, "asset-based 3D models"; initial asset creation "requires CAD data or product specifications"; deploys in approximately 90 days without replacing back-end systems; pricing not stated.
- https://www.threekit.com/blog/best-ai-buying-assistant-platforms-for-b2b-commerce (Apr 22, 2026, Threekit ranks itself first): lists real-time 3D and AR visualization as a feature; pricing "Enterprise" with a custom quote; ChatSKU not mentioned.
- https://www.threekit.com/blog/best-cpq-and-guided-selling-software-for-manufacturers (Apr 21, 2026): says the target is manufacturers with dealer or distributor networks selling complex, configurable products; agent "trained on the full product catalog, pricing logic, and business rules"; "Most manufacturers are live within 90 days"; does not address simple catalogs or who it is not for.
- These are self-ranking marketing posts. Use only for capability statements Threekit makes about itself, never for ratings.

### 1.9 Pricing, demo, trial [THREEKIT]
- https://www.threekit.com/pricing (2026-11-11): no prices, plan names or trial. FAQ says pricing is "custom", dependent on number of products, visualization brand, timeline and budget. Process: "Get Pricing", Schedule an Initial Meeting, Complete Our Project Survey, Discuss Quote, Talk to Sales.
- https://www.threekit.com/demo (2026-11-11): "Request a demo"; "90 Days to go live" shown; form fields and next steps not described; no trial or self-serve option mentioned. Suggests bringing a sample quote, a product with several options, and your current quoting system.
- https://www.threekit.com/customers (2026-11-11): Andersen (20%+ progression rate, 95%+ website leads when customers engage) and Sloan (4x faster quoting); other named customers without metrics; project timelines not stated. Industries: furniture, building materials, sports equipment. All vendor claims; do not use numbers.

### 1.10 Integrations (what is actually stated)
- Home page: Threekit "sits alongside" Salesforce, Oracle ERP Cloud, Infor, SAP, Epicor and HubSpot (extractor rendering of the home page; no integrations page is linked). Blog: sits in front of CPQ, ERP, PIM and commerce systems. Platform pages: no connectors named; handoff is built by "your team or integrator."
- Safe wording: "Threekit's home page names Salesforce, Oracle ERP Cloud, Infor, SAP, Epicor and HubSpot as systems it sits alongside; its handoff page says your team or an integrator builds the connection."

### 1.11 Fetch problems (recorded)
- https://www.threekit.com/get-a-demo: HTTP 404 on fetch, although a search result listed it (title "Get a demo of Threekit's AI-native CPQ"). Used https://www.threekit.com/demo instead, which loaded.
- https://www.threekit.com/industry/building-materials: 404 on fetch (listed in search). Not used.
- https://www.threekit.com/ai-platform-for-doors-windows: 404 on fetch (listed in search). Not used.
- Not fetched: /lp/best-product-configurators-manu, /salesforce-quote-agent, Trust Center. The AI Visual Configurator page named in nav was not located. Web Leads Agent page was not located; the Sales Agent page refers to it but does not describe it.
- No 403s from Threekit. No Threekit page carries a "last updated" date except blog posts (dates above).

## 2. ChatSKU facts (brand.md plus chatsku.com, checked 2026-11-11 where stated)

Entity sentence (reuse; consistent with prior posts): ChatSKU is an AI catalog assistant for B2B manufacturers, distributors and wholesalers. It turns your existing catalog (PDF, Excel, CSV or ERP export) into a 24/7 assistant that answers buyer questions, builds quotes and captures leads, installed with one line of code and no site rebuild.

Fetch note: chatsku.com/features/, /faq/ and /complex-configuration/ fetched fine through the extractor today (no 403).

Verified (source, date)
- Setup: "One line of code, one day." and "Most teams go live in under 4 hours." (/features/, 2026-11-11). FAQ: "Most businesses go live the same day" and white-glove onboarding for every customer (/faq/, 2026-11-11). Use one phrase across the post: "one line of code, live in under a day". Note the 4-hour vs same-day vs under-a-day wording differs across pages.
- No developer needed if you can paste a line of code into your website (/faq/, 2026-11-11).
- Catalog input: CSV with flexible column mapping, PDF catalog, manual entry; ecommerce or ERP backends can be connected and synced "directly" (/faq/, 2026-11-11). Update products anytime in the dashboard. Variants are "automatically detected and grouped" (/faq/).
- Quote flow: buyers add items to a quote and submit a request through chat (/faq/). Team review, adjust, send back (from 2026-11-10 research of /faq/).
- Customer groups with group-based discounts (/faq/); paid plans only, not the free trial (/chatsku-pricing/, per 2026-11-05 and 2026-11-10 notes).
- Complex queries: /complex-configuration/ (2026-11-11) says it "understands multi-attribute queries natively," lets buyers combine finish, size, quantity, terms and lead time in one message, matches against full catalog data, surfaces exact SKUs or alternatives, and routes complex inquiries into a quote workflow. The page does NOT mention product options, compatibility rules, bundles, or visual/3D configurators.
- Free trial exists (/faq/, /features/: "Start free, no credit card required"). Do not quote trial limits or prices (conflicts across pages; precedent from Algolia and Distro notes).
- Platform pages: Magento, BigCommerce, Shopify B2B (features page links), WooCommerce (earlier research).
- Builder: Virtina team, 14 years (brand.md). Mention at most once.

Unverified or must not claim
- Rule-based configuration engine, option compatibility rules, constraint logic, 3D/2D/AR visualization, product configurator UI, CAD handling. ChatSKU pages do not describe them. State plainly that ChatSKU is not a configurator.
- Stock or inventory checks: not stated on /features/ or /faq/. Do not claim.
- Named ERP connectors: none named on ChatSKU pages. ERP sync described only as "connect to your backend" under white-glove onboarding.
- Live AI-to-human transfer: /faq/ and /features/ do not state it. Use "a quote request your team reviews".
- Dealer routing, lead qualification fields (budget, timeline, decision-maker): not described on ChatSKU pages. Do not claim.
- Phone agent ("Kate"), speed/accuracy figures, home-page 2% conversion stat, "every plan includes every feature": exclude (carried-over rules).
- Pricing figures and trial-day counts: exclude.
- Photo or image input: ChatSKU image search is listed on the pricing page per earlier notes but excluded from trial; not verified today. Do not compare with Threekit's photo-to-configuration.

## 3. Uniqueness check

Corpus sweep 2026-11-11 of clients/chatsku/output/drafts (51 files): "Threekit" appears in 0 drafts; it appears only in research and brief notes (the Zoovu brief tells the writer NOT to cite Threekit's scoring; trend-topics-2026-11-06 explicitly rejected Threekit as a target: "different job," no trend). "configur*" appears in 21 drafts (83 hits), 29 of them in the Zoovu draft.

Not re-fetched live today (could not hit chatsku.com /blog/ for every post): I could not re-read post 4234 or the other bodies. The status of 4234 (just published, per the user) is not visible to me; assume it is the Algolia post ("chatsku-vs-algolia" draft has a matching 2026-11-10 file). Confirm.

Overlap by post (headings, from local draft files unless marked)
- Zoovu (4119) is the main overlap. Its H2s: "Are you solving finding and asking, or configuring and quoting?", "How do quotes differ, a request or a configuration?", "When does Zoovu fit better, and when does ChatSKU?", and FAQ "Which is better for configurable products?". The Zoovu post also uses Visual CPQ. A Threekit post that again argues "finding vs configuring" would duplicate it. Must link to the Zoovu post once and take a different lane.
- 294 best-b2b-catalog-chatbots-2026: roundup; per 2026-11-05 notes lists Coveo, Bloomreach, Tidio, Algolia, Zoovu, HumCommerce; no Threekit row found in my greps.
- 266 b2b-catalog-conversion-rate: find-to-buy conversion frame. Do not reuse.
- 4090 build-or-buy H2s: what an assistant must do; model API vs vendor; three paths; ownership cost; when building is right; hybrid; 30-day test. The "hybrid" and "30-day test" devices are used; do not reuse.
- 4078 best platforms: four store platforms. No overlap.
- 3956 (AI sales agent vs chatbot vs sales rep, Format D) and 3461 (ChatGPT vs catalog chatbot): not brand-vs-brand; avoid "agent vs chatbot vs rep" framing. Not re-read this session.
- 2468 how-ai-product-search-works: retrieval mechanics. Do not touch.
- 4095 HumCommerce, Distro (4175 per user numbering?), Algolia (4234): sibling skeletons ("What are X and Y", side-by-side table, "when does X fit", PAA, FAQ with "Can I use both?" and "Does either publish pricing?"). Algolia H2 devices to avoid copying: "Who has to build the buyer experience?", "Should you choose Algolia, ChatSKU, or both?" with three H3s, "who keeps it running". Distro devices: "Gate 1..4".
- Algolia sibling's "what does each need from my team" device is already used in its FAQ ("What does each need from me to start?"). Threekit post can use "inputs" framing but should make it an "ingredients list" (rules, assets, data) with a different shape.

Which angle is open
- Open: "What each tool needs from you before it works." A configurator or CPQ agent needs fitment rules, compatibility data, pricing logic, optionally CAD or images (Threekit's own lists); a catalog assistant needs a catalog file. Use that as the spine, then who the buyer is (dealer channel and rep vs your own website buyer), and the order of operations "first answer questions, later configure." No existing post compares rule-and-asset requirements.
- Second open lane: Threekit's repositioning as CPQ. Nobody on the site explains that a "configurator" and a "catalog Q&A assistant" can sit on the same product page for different questions.
- Closed: "finding and asking vs configuring and quoting" (Zoovu), build-effort and "developer vs finished product" (Algolia), "rep-side vs buyer-side quoting" (Distro), delivery model and ERP-first (HumCommerce), agent vs chatbot vs rep (3956).
- Suggested format: A or E is worn out; Format D (playbook) was used by Distro; B by Zoovu, Algolia likely D. Consider Format C-style "a checklist of five inputs" only if the analyzer can keep it neutral (rules say C must take a position). Alternative: Format B with questions as H2s built around the ingredients list. Analyzer decides.
- Collision to watch: post 266/294 vocabulary ("passive catalog", "complex configuration" problem page). ChatSKU has a /complex-configuration/ page; the post must link it and not claim ChatSKU configures products.

## 4. Product-fit verdict (honest)

Fit with ChatSKU's owned themes: weak to medium. brand.md themes: after-hours capture, quote workflow, customer-group pricing, catalog-to-chat without rebuilds, ROI. A Threekit comparison touches only "catalog-to-chat without rebuilds" and quote workflow. It does touch the /complex-configuration/ problem page (an existing ChatSKU problem page), which is why it is arguable. Weak on search demand: trend-topics-2026-11-06 rejected Threekit for no trend and a different job; no demand data was gathered today.

Risk of misleading: HIGH if framed as head to head. Threekit is an enterprise CPQ for configurable products sold through dealers (rules, validation, handoff to ERP, optional 3D/AR in its blogs). ChatSKU does not configure products, has no rule or compatibility engine on its pages, no dealer routing, no stock checks, no visual configurator. A "who wins" table would pit a quote-request assistant against a CPQ.

Honest framing to propose: "Threekit or ChatSKU: which problem do you have?" State in the first paragraph that they are different tools. One answers "what do I need and is this combination valid?" (Threekit, rules-driven). The other answers "do you have this, what does it cost for my group, and can I get a quote?" from catalog files (ChatSKU). Recommend only if the reader's catalog is genuinely configurable: if every sale needs a valid combination of options, Threekit is the better fit and ChatSKU should say so; if the catalog is SKU-based with variants, specs and tiered prices, ChatSKU fits. Offer "both" as a possibility only as a design pattern (not a documented integration; neither vendor documents one).

Recommendation to orchestrator: the post is publishable under 11b if (a) the claim list stays inside the pages above, (b) ChatSKU is never described as a configurator, (c) it is framed as scope and inputs, not a winner. If the user wants a stronger product-fit topic, a better ChatSKU-owned angle is untouched ("quote workflow" lane). Otherwise proceed with the honest framing.

## 5. Comparison criteria (12 rows)

Source dates: Threekit cells from Threekit pages 2026-11-11; ChatSKU cells from brand.md and chatsku.com pages 2026-11-11 (or 2026-11-10 where noted).

| # | Criterion | Threekit | ChatSKU | Source and date |
|---|---|---|---|---|
| 1 | What it is | AI-native CPQ platform for manufacturers: needs analysis, configure, price, quote, handoff | AI catalog assistant that answers buyer questions, builds quote requests, captures leads | threekit.com home; brand.md; 2026-11-11 |
| 2 | Core job | Guide to one valid configuration of a configurable product, then price and quote it | Answer product and price questions from your catalog and start a quote request | threekit.com/platform; chatsku.com/complex-configuration; 2026-11-11 |
| 3 | Who uses it | Sales teams, dealers, website visitors | Buyers on your website; your team reviews quotes | threekit.com home; chatsku.com/faq; 2026-11-11 |
| 4 | Catalog input | Product catalog plus fitment rules; blog says it reads PDFs, spreadsheets, databases | PDF, CSV, manual entry; ecommerce or ERP sync | threekit.com blog 2026-06-17; chatsku.com/faq; 2026-11-11 |
| 5 | Rules your team must supply | Fitment rules, compatibility data, pricing and margin logic; dealer territory data for routing | None described beyond catalog data and customer-group discounts | threekit.com /needs-analysis, /sales-agent, blog; chatsku.com/faq; 2026-11-11 |
| 6 | Visual assets | Blogs describe 3D and AR built from CAD data; current platform pages do not mention 3D | Not described; no visual configurator on its pages | threekit.com blog 2026-10-05; chatsku.com/features; 2026-11-11 |
| 7 | Quotes | Quote PDF plus structured payload, locked and revisable; approval routing scoped separately | Buyer submits a quote request in chat; your team reviews and sends | threekit.com/platform/quote; chatsku.com/faq; 2026-11-11 |
| 8 | Customer-specific pricing | Role-based price visibility; contract pricing stays in the system that manages it | Customer groups with group discounts, paid plans only | threekit.com/platform/price; chatsku.com/faq, /chatsku-pricing; 2026-11-11 |
| 9 | Systems it connects to | Home page names Salesforce, Oracle ERP Cloud, Infor, SAP, Epicor, HubSpot as "alongside"; handoff built by your team or integrator | Platform pages for Magento, BigCommerce, Shopify; ERP sync via onboarding, no connectors named | threekit.com home, /platform/handoff; chatsku.com; 2026-11-11 |
| 10 | Time to go live | Vendor statements: 8 weeks for the web agent (Sales Agent page), 90 days elsewhere | One line of code, live in under a day (vendor claim) | threekit.com /sales-agent, /demo; chatsku.com/features; 2026-11-11 |
| 11 | Pricing | Not published; custom, via a pricing form | Pricing page exists; figures not quoted here; free trial | threekit.com/pricing; chatsku.com; 2026-11-11 |
| 12 | Free trial or demo | Demo request; no trial mentioned | Free trial; live demo | threekit.com/demo; chatsku.com/signup, /demo; 2026-11-11 |

Row cautions: row 6 (never say Threekit "does" 3D today without "its blog describes"), row 10 (both vendor claims; Threekit pages disagree), row 11 (ChatSKU cell deliberately quotes nothing), row 5 (ChatSKU "none described" is an absence on pages, not a claim that nothing is needed).

When Threekit is the better fit (all from its own pages): every order needs a valid combination of options ("thousands of valid permutations"), you sell through dealers or channel partners, you want pricing and quoting rules inside one platform, you want visuals and have CAD data, and you have a budget and a multi-week project.

When ChatSKU is the better fit: catalog in PDF, Excel or CSV, mostly SKU-based with variants and price tiers, no developer time, wants live in about a day with a free trial, buyer questions and quote requests at your own site matter most.

Both: Threekit says its agent sits in front of systems; neither company documents a combined setup. A design idea (not a feature): configurator for the build-to-order product line, catalog assistant for standard SKUs, parts and accessories. Say "verify with both vendors".

## 6. Buyer questions (inferred, not scraped; no PAA tool available)

1. Is Threekit a chatbot, a configurator or a CPQ?
2. What does Threekit need from me before it works (data, rules, 3D assets)?
3. How long does Threekit take to launch? (8 weeks vs 90 days, vendor statements.)
4. How much does Threekit cost? (Not published; custom quote.)
5. Can an AI catalog assistant handle configurable products, or do I need a configurator?
6. Do I need a CPQ if I only want buyers to ask questions and request quotes?
7. Can I use a catalog assistant alongside a CPQ or configurator?
8. Does Threekit work if my catalog is in PDFs and spreadsheets? (Threekit blog: reads PDFs, spreadsheets, databases; still needs rules.)

## 7. Honest gaps and risks

- Threekit 3D/AR is documented only in older blog posts; current platform pages are silent. Date every 3D statement.
- Threekit time-to-live conflicts across its own pages (8 weeks vs 90 days). Do not pick one as truth.
- Threekit's integrations are not on a dedicated page. The home-page list is extractor-rendered; confirm in a browser.
- Three Threekit URLs from search results 404 on fetch (get-a-demo, building-materials, doors-windows). Do not link them.
- Threekit's web-agent specifics (Web Leads Agent page) were not found; some website-agent claims rest on the Sales Agent page and the June 2026 blog.
- ChatSKU side is thin on exactly the points where Threekit is strong: rules and compatibility, dealer routing, stock, visuals, named ERP connectors, live human handoff. The post must say so rather than fill the gap.
- Ask the owner: (a) can ChatSKU handle build-to-order or configurable products in any way (variants only?), (b) approved sentence on what ChatSKU does with a configurable-product question, (c) approved wording on pricing, and (d) whether to link Threekit at all. Rules allow at most 2 external links and still say "no links to competitors" in the checklist; precedent is a dated link to the vendor's own page. Suggested external links: https://www.threekit.com/platform and https://www.threekit.com/pricing.
- No demand data. Trend scan rejected this pairing on 2026-11-06. Never promise AI citations or traffic.
- Threekit's blog posts rank Threekit first and do not mention ChatSKU, so it is a competitor-authored source. Used only for capability statements.
- Inconsistency on our site: post 294 and Zoovu 4119 should be checked so they do not contradict Threekit statements (294 does not appear to name Threekit).
- No fabricated customer counts or stats; all Threekit numbers above are labeled vendor claims and excluded from the post.
- No em dashes in the eventual post. Quotes: each source quoted once, under 15 words.

## 8. Link suggestions (verify 200 before use)

Internal: https://chatsku.com/, /demo/, /signup/, /features/, /complex-configuration/ (fetched 200 today), /ai-sales-assistant-b2b-ecommerce/, /faq/, /rfq-automation-manufacturers/, /best-b2b-catalog-chatbots-2026/, the Zoovu post (confirm live slug), /how-ai-product-search-works/ (only if needed).
External (max 2, dated): https://www.threekit.com/platform and https://www.threekit.com/pricing.

## Sources (all fetched 2026-11-11 unless noted)
- https://www.threekit.com/
- https://www.threekit.com/platform
- https://www.threekit.com/platform/needs-analysis
- https://www.threekit.com/platform/configure
- https://www.threekit.com/platform/price
- https://www.threekit.com/platform/quote
- https://www.threekit.com/platform/handoff
- https://www.threekit.com/sales-agent
- https://www.threekit.com/pricing
- https://www.threekit.com/demo
- https://www.threekit.com/customers
- https://www.threekit.com/blog/10-ai-agent-workflows-for-complex-b2b-catalogs
- https://www.threekit.com/blog/best-visual-cpq-platforms-for-dealer-sales-in-2026
- https://www.threekit.com/blog/best-cpq-and-guided-selling-software-for-manufacturers
- https://www.threekit.com/blog/best-ai-buying-assistant-platforms-for-b2b-commerce
- https://chatsku.com/features/, /faq/, /complex-configuration/
- 404 on fetch: https://www.threekit.com/get-a-demo, /industry/building-materials, /ai-platform-for-doors-windows
