---
title: "Shopify Plus vs BigCommerce Enterprise vs Custom WooCommerce: What to Choose When You Outgrow Your Platform"
client: virtina
date: 2026-11-19
topic: Choosing the next platform (Shopify Plus, BigCommerce Enterprise tier, custom WooCommerce) after outgrowing a starter or standard setup
audience: Owners and ops leads of growing B2B and B2C stores, roughly $1M-$50M GMV, on Shopify standard, BigCommerce standard, cheap-hosted WooCommerce, Wix, Volusion
stage: research
slug: outgrow-platform-plus-bc-woo
---

# Research notes: outgrowing your platform (Plus vs BigCommerce Enterprise vs custom WooCommerce)

All facts below were read on 2026-11-19 from pages actually opened with WebFetch. Search-result snippets were NOT used as facts. Where a page could not be read, it is stated.

## 0. Uniqueness check (reported for the analyzer)

Inventory `published-posts-inventory.md` is stale (last_updated 2026-09-09) and indexes posts only. Related posts were therefore read live. Related Virtina content, with the H2s the new post must NOT repeat:

| URL | H1 | Body H2s (verbatim, trimmed of site boilerplate) |
|---|---|---|
| /shopify-or-bigcommerce-for-wholesale/ (43907) | BigCommerce vs Shopify for B2B: which handles quotes, price lists and company accounts? | How do they compare at a glance? / Do you still need Shopify Plus to run B2B? / Which platform handles quotes better? / ...price lists and quantity rules better? / ...company accounts and sales reps better? / How do net terms, quick orders and approvals compare? / Which platform connects to your ERP more easily? / Which platform should you pick for your buyers? |
| /woocommerce-vs-bigcommerce/ (43728) | WooCommerce vs BigCommerce for Growing Stores: Which Is Better in 2026? | Which is better for a growing store... / How do they compare side by side? / How much does each platform really cost? / Does BigCommerce charge transaction fees, and does WooCommerce? / Which platform is easier to run day to day? / Which one handles growth and B2B better? / How do they compare for SEO and speed? / When should you choose WooCommerce, and when BigCommerce? / Can you switch from one to the other later? |
| /wix-vs-shopify-vs-woocommerce/ (44098) | Wix vs Shopify vs WooCommerce: When Should You Leave Wix? | Should you leave Wix for Shopify or WooCommerce? / ...compare at a glance? / What are the signs you have outgrown Wix? / What does each platform really cost over 12 months? / Shopify or WooCommerce: which replacement fits your store? / What breaks when you migrate off Wix? / When should you stay on Wix? |
| /shopify-vs-shopify-plus/ (27145, 2022) | Shopify Vs. Shopify Plus: Choosing the Right eCommerce Plan... in 2022 | Fundamentals / How Does Shopify Work? / What Can You Sell on Shopify? / Comparison Between Shopify and Shopify Plus / Key Differences / Shopify Plus as an Enterprise eCommerce Platform / Should You Migrate to Shopify or Shopify Plus? |
| /shopify-plus-features/ | Why High-Growth B2B Brands Are Choosing Shopify Plus in 2026 | What is Shopify Plus and who is it for? / core capabilities / multi-store setup / scale and performance / enterprise features / built-in B2B features / how Plus differs from standard / top brands / where Plus is heading |
| /bigcommerce-enterprise-features/ (38301, 2025) | BigCommerce Enterprise Features: How to Scale Your Business | What is BigCommerce Enterprise? / Why Choose it for Scaling? / Features for Scaling (10 H3s) / How to Get Started / Preparing for a Multistore Setup |

Other related: /best-platform-for-healthcare-ecommerce/ (40424, WooCommerce vs BigCommerce vs Shopify for healthcare), /ecommerce-platforms-comparison/ (29137, WooCommerce vs Magento vs BigCommerce vs Shopify, 2022), /why-businesses-are-leaving-shopify/ (42441), /shopify-vs-woocommerce/ (36721). Cluster is saturated (6+ posts), so a sub-niche angle is mandatory (Section 5).

Check 1 (title overlap): no 3+ consecutive content words with any title read. "Shopify Plus" and "Shopify Vs." are only 2-word overlaps. PASS (analyzer to confirm against the full 2026-09-09 to 2026-11-19 post list, which this inventory lacks).
Check 2 (slug): every natural slug contains `shopify`, `bigcommerce` or `woocommerce`, which collides with many slugs. Proposed slug `outgrow-platform-plus-bc-woo` (frontmatter) is deliberately abbreviated; analyzer should pick a final slug that avoids 2+ shared words with `shopify-vs-shopify-plus`, `woocommerce-vs-bigcommerce`, `ecommerce-platforms-comparison`.
Pages sweep (rule Pre-check 0 via /wp-json/pages and /search) NOT run by me. Analyzer/publisher must run it.

## 1. Direct answer (100 words)

Choose Shopify Plus when you want a managed platform with deep checkout control and a lean team. Choose BigCommerce at its top tier when you need heavy API volume, many storefronts, or built-in B2B quoting and company accounts, and you accept a sales-quoted price. Choose custom WooCommerce when you need to own the code and data and can fund developers, hosting, and security. Stay put if a plugin, a cleanup, or better hosting removes the limit you hit. Move when the limit is structural: checkout logic, API throughput, B2B pricing rules, or catalog complexity. (Count: about 100 words.)

## 2. VERIFIED FACT BANK (all "read 2026-11-19")

Naming note: BigCommerce docs now name plans Core, Growth, Scale, and Performance. The docs I read use "Performance" for the top contracted tier; the B2B Edition support guide search snippet used "Enterprise" but that page errored when opened. I did NOT find an opened BigCommerce page stating "Performance = Enterprise". Write "BigCommerce's top (Performance/Enterprise-tier) plan" only after the analyzer decides how to word it; see DO NOT CLAIM.

### Shopify Plus: pricing and fees
1. Plus costs $2,500 USD/month on a 1-year term or $2,300 USD/month on a 3-year term (US and countries without local currency). Source: https://help.shopify.com/en/manual/intro-to-shopify/pricing-plans/plans-features/shopify-plus-plan (read 2026-11-19). Pricing "subject to change" per the page.
2. Higher-volume businesses "might" pay a variable platform fee based on revenue and business model, different for B2B and D2C. No percentage or GMV threshold is published on that page. Same source. (The shopify.com pricing pages geolocated to INR and showed "from INR 175,000/mo", so USD figure comes from the Help Center page only.)
3. Third-party payment provider fee on Plus: 0.2%. Per-plan third-party fees: Basic 2%, Grow 1%, Advanced 0.6%, Plus 0.2% (displayed in INR-localised page, percentages are currency-independent). Source: https://www.shopify.com/pricing (read 2026-11-19).
4. Plus includes unlimited staff accounts, up to 9 expansion stores (each live one needs a theme license), up to 200 locations, unlimited staging stores, up to 25 headless storefronts, unlimited B2B catalogs, 1 TB file storage, priority 24/7 support. Source: Shopify Plus plan Help page above.

### Shopify: checkout, Functions, API, variants
5. Standard checkout customisations are available on Basic and up; "advanced checkout customization features" and apps customising the information, shipping, and payments pages are Plus-only; Checkout Branding API is Plus-only. Source: https://help.shopify.com/en/manual/checkout-settings/checkout-extensibility
6. Custom (non-public) apps containing Shopify Functions are available only on Plus; public App Store apps with Functions work on any plan. Source: https://shopify.dev/docs/apps/build/functions
7. GraphQL Admin API restore rates: Standard 100 points/sec, Advanced 200, Plus 1,000, Shopify for enterprise (Commerce Components) 2,000. A single query may not exceed 1,000 cost points. Source: https://shopify.dev/docs/apps/build/apis/graphql-admin/rate-limits
8. Variants and options: up to 2,048 variants and 3 options per product (workarounds: apps or line item properties; Plus-only Combined Listings add up to 3 more options). Stores with 500,000+ variants are limited to 10,000 new variants/day via app or CSV; Plus is exempt. Some themes/apps may not support more than 100 variants. Source: https://help.shopify.com/en/manual/products/variants/add-variants and https://shopify.dev/docs/api/usage/limits
9. B2B is on Basic, Grow, Advanced and Plus (not Starter/Retail). Companies get custom pricing, currency, products, payment and shipping methods. Plus page lists unlimited B2B catalogs. Source: https://help.shopify.com/en/manual/b2b and the Plus plan page. Detail from Virtina's own read on 2026-11-09 (post 43907, not re-verified by me): below Plus a catalog can be assigned to three active B2B markets; deposits Plus only; no native quote object (draft orders). Treat as Virtina-internal, not primary.
10. Checkout upgrade: non-Plus stores must upgrade Thank you and Order status pages by August 26, 2026 (date now past); Additional scripts became view-only August 28, 2025. Source: https://help.shopify.com/en/manual/checkout-settings/checkout-extensibility/checkout-upgrade
11. Security: Shopify states it is certified Level 1 PCI DSS compliant and has SOC 2 Type II and SOC 3 reports; merchants keep their own privacy-law duties. Source: https://www.shopify.com/security
12. Shopify's own Plus marketing claims (vendor claims, commissioned research, not neutral): 33% lower TCO on average (Shopify-commissioned, Nov 2023-Feb 2024); 20% faster implementations (EY, Oct 2025); renders up to 1.4x faster than BigCommerce and 2.4x faster than WooCommerce (about 200,000 data points). Source: https://www.shopify.com/plus. If used, attribute plainly as Shopify's claim.

### BigCommerce
13. REST API limits: Core/Growth 20,000/hour (150 per 30 sec); Scale 60,000/hour (450 per 30 sec); Performance "unlimited (subject to API terms)" per the Platform Limits article; the API rate-limits page says an Unlimited Rate Plan applies to some Performance clients, has no request rate limits, but may still hit infrastructure limits. Account-based calls: 2,000/hour on all plans. Sources: https://docs.bigcommerce.com/docs/start/best-practices/api-rate-limits and https://support.bigcommerce.com/articles/en_US/Knowledge/Platform-Limits
14. Catalog limits: 600 variants/SKUs per product; 250 option values per option; Stencil storefronts 250,000 products each; Catalyst 500,000; inventory locations Core 4, Growth 5, Scale 8, Performance 100; Stencil storefronts up to 8 (depends on billing plan), Catalyst up to 15. Source: Platform Limits article (the page's age metadata is unclear; confirm before publish).
15. Open Payment Provider fee: applies to payments outside the Embedded Payment Provider list (open gateways, offline methods) for stores on self-serve plans; Performance stores under contracted terms are not subject to it. No percentage on that page. Source: https://support.bigcommerce.com/articles/en_US/Knowledge/Available-Payment-Gateways
16. Pricing: bigcommerce.com/pricing returned HTTP 403 to my fetch. I did not bypass. BigCommerce plan prices and top-tier price could NOT be read; do not state them. The WooCommerce pricing page lists BigCommerce Core at $29/month with a $50k online revenue cap and 2% third-party fee (competitor-authored, treat as WooCommerce's claim).
17. Multi-Storefront: sell from one store through multiple storefronts, marketplaces, POS, custom channels from a single catalog, via Channels and Sites objects. Plan availability not stated on the doc. Source: https://docs.bigcommerce.com/developer/docs/admin/multi-storefront/overview
18. B2B Edition: company accounts, sales quotes, invoice management for net terms, user roles, sales agent roles, Buyer Portal. Enabled by installing the app and contacting BigCommerce support; no plan tier or price stated in the docs. Source: https://docs.bigcommerce.com/developer/docs/b2b-edition/getting-started/overview. Virtina-internal (post 43907, 2026-11-09, not re-verified): up to 5 hierarchy layers, 500 companies per hierarchy, 7 quote statuses.
19. Custom checkout: the Checkout SDK lets you build your own checkout page in vanilla JavaScript. Source: https://docs.bigcommerce.com/developer/docs/admin/checkout-and-cart/checkout-sdk/overview. The docs page did NOT state PCI or auto-update consequences when opened; a search summary said it did, so do not claim it (see DO NOT CLAIM).

### WooCommerce
20. Core is a free, open-source plugin with no monthly subscription; GPL-2.0 license. Sources: https://woocommerce.com/pricing/ and https://github.com/woocommerce/woocommerce
21. WooCommerce's own page puts hosting at about $25 to $350/month for most stores and extensions at about $29 to $299/year each; WooCommerce adds no fees of its own, only processor fees. WooPayments listed at roughly 2.50-2.90% + 30 cents. Source: https://woocommerce.com/pricing/ (vendor page, figures are WooCommerce's estimates).
22. HPOS stores orders in dedicated tables instead of post/postmeta; stable in WooCommerce 8.2 (October 2023) and on by default for new stores; existing stores enable manually. Docs make qualitative scalability claims only, no benchmarks. Source: https://developer.woocommerce.com/docs/features/high-performance-order-storage/
23. Store API: public unauthenticated `wc/store/v1` endpoints for cart/checkout/product front-ends; docs do not mention rate limiting. Source: https://developer.woocommerce.com/docs/apis/store-api/
24. Site owner, not the platform, owns hosting, updates, and security (inference from self-hosted model; WooCommerce page says you "fully own your site, code, and data"). Source: https://woocommerce.com/woocommerce/ . No PCI docs page could be opened (developer security page was 404).
25. Virtina's own WooCommerce cost page (internal, 2026): bug fix $100-$800, hourly developer $50-$100, migration $1,500-$8,000, redesign $4,000-$25,000, maintenance from $400/month; hosting, premium plugins, themes billed separately. Source: https://virtina.com/woocommerce-development-cost/

### Cross-source conflict flagged
- Shopify Plus API: a search summary mentioned an older changelog (500 pts/sec) vs current docs (1,000). I could not open that changelog (404). Use only the 1,000 figure from the opened docs page.
- Shopify Advanced price: WooCommerce's page shows $399/month; I could not read Shopify's USD standard pricing (INR geolocation). Do not state Shopify standard USD prices.

## 3. DO NOT CLAIM (plausible but unverified)

- Shopify Plus variable platform fee percentage (any "0.40%" or GMV threshold such as "$800,000/month"): only a third-party blog suggested a threshold, Shopify publishes no figure.
- Shopify Plus "10x" or "500%" API figures beyond what Shopify's page said ("Up to 10x API rate limits on select APIs"): attribute to Shopify marketing if used, with no bucket size.
- GraphQL bucket sizes per plan (not on page).
- Any BigCommerce plan price, the top-tier price, or that Enterprise is "$X/month". Say custom quote, but note even that was not confirmed from a BigCommerce page (pricing page 403). Safer: "BigCommerce does not publish a top-tier price in its docs".
- That "BigCommerce Enterprise" equals the "Performance" plan, or that BigCommerce has zero transaction fees. Only the Open Payment Provider fee rule above is verified.
- BigCommerce Enterprise API limit of any number (7,000,000/30 sec, 2,000,000/hour came from third-party sites and conflict).
- B2B Edition included in Enterprise or priced as an add-on (page did not say).
- BigCommerce multi-storefront counts by plan (only "up to 8 Stencil, 15 Catalyst, depends on plan").
- That BigCommerce custom checkout makes you fully PCI-responsible or blocks updates (not found on the page I opened).
- WooCommerce PCI duties and exact "WooCommerce can handle X orders/hour" (no benchmark in docs).
- WooCommerce multi-currency/multi-store as core features (not verified; they are plugin/multisite territory).
- Any "Shopify Plus is faster than WooCommerce" as fact: it is Shopify's commissioned claim.
- Data portability/export rules for Shopify and BigCommerce (not opened).
- Any market-share, "X% of merchants outgrow" stat. None sourced.
- Any competitor agency name or link, any ChatSKU mention.

## 4. Decision signals

### Choose Shopify Plus when
- Checkout logic is your pain (advanced checkout customisation and Functions in custom apps are Plus-only).
- You want one managed vendor for hosting, security (PCI Level 1 stated) and updates, and have no in-house developers.
- You run several brands or regions and want expansion stores (up to 9) under one plan.
- Your catalog fits 2,048 variants and 3 options per product, or you accept an app workaround.
- You mostly sell DTC with some wholesale; B2B catalogs are unlimited on Plus.
- The ~$2,300-$2,500/month entry price plus a possible variable fee is small against your GMV (compare against your current app stack).

### Choose BigCommerce's top tier when
- API throughput is the bottleneck: standard plans cap at 150 to 450 requests per 30 seconds, while the top plan is documented as unlimited subject to terms.
- You need B2B Edition features (company hierarchy, native quotes, invoices on net terms) in a hosted platform.
- You need many storefronts or channels from one catalog, or big inventory-location counts (100 on Performance).
- You need 600 variants per product with many option values and prefer open payment choice, noting the Open Payment Provider fee is waived under contracted terms.
- You can tolerate a quote-based, non-public price and negotiating.

### Choose custom WooCommerce when
- You need to own code and data and deploy custom pricing, quoting, ERP, or catalog logic that no SaaS checkout permits.
- Your costs should scale with infrastructure and developer hours, not revenue-linked platform fees.
- You have, or will hire, a team for hosting, updates, security, and PCI scope. Budget the whole stack, not the free core.
- You already live in WordPress content and want commerce inside it.
- Orders volume is high: enable HPOS (default on new stores since 8.2) and use proper hosting.

### Do NOT replatform when
- The limit is a plugin conflict, slow hosting, or an unoptimised theme (post 42074 diagnostic).
- You are still on a plan below the gate that unlocks the feature (for example, Shopify B2B is available on Basic and up, so you may not need Plus for B2B).
- Revenue is under what the new fee structure and migration project would cost within 12 months.
- You cannot staff the destination (WooCommerce) or fund the migration and SEO redirect work.
- Peak season is within roughly 90 days [judgement, no source].

## 5. Proposed unique angle

Existing posts are feature-by-feature (Plus features, BigCommerce Enterprise features), two-platform comparisons (Woo vs BC, Shopify vs BC for B2B), or exit-one-platform (Wix, Shopify leaving). None answers: "Which LIMIT did you hit, and which of the three top-tier paths removes exactly that limit?"

Angle: "limit-first" decision. Frame by the specific ceiling (checkout logic, API throughput, catalog/variant complexity, B2B pricing rules, multi-store, ownership/risk, team size) and map each to Plus / BC top tier / custom Woo, using documented numbers (variant caps 2,048 vs 600, API 100-1,000-2,000 points/s vs 150-450 per 30s vs unlimited, 0.2% gateway fee). Add:
- Total cost of ownership SHAPE, not totals: flat+variable fee (Plus), quote-based (BC), hosting+extensions+developer hours (Woo). Mark unpublished numbers as unpublished.
- Control vs managed trade-off table.
- Migration effort and risk per path, team required, and a "do nothing" test. Keep it out of B2B-quote feature depth (owned by 43907) and out of Woo-vs-BC cost and transaction fee detail (owned by 43728) by linking instead.

Format suggestion: Format D (decision tree) with Format B-style question H2s, per the user's AI-visibility ask. Analyzer confirms recency rotation.

## 6. Internal link candidates (all fetched on 2026-11-19, pages loaded; redirects not inspected by WebFetch, so publisher must recheck 200 without redirect)

REQUIRED:
- https://virtina.com/platforms/shopify-development-services/ (H1 Shopify Development Services; user's "Shopify Plus page")
- https://virtina.com/platforms/bigcommerce-development-services/ (H1 BigCommerce Development Company in the USA)
Others (loaded):
- https://virtina.com/platforms/woocommerce-development-services/
- https://virtina.com/shopify-migration-services/
- https://virtina.com/bigcommerce-migration-services/ (the fetch tool said it worked from pasted text; recheck)
- https://virtina.com/woocommerce-development-cost/
- Posts: /shopify-or-bigcommerce-for-wholesale/, /woocommerce-vs-bigcommerce/, /wix-vs-shopify-vs-woocommerce/, /shopify-vs-shopify-plus/, /shopify-plus-features/, /bigcommerce-enterprise-features/ (all loaded), also /woocommerce-hpos-migration/ and /woocommerce-b2b-performance-fix/ (from inventory, not re-fetched; verify before use).
Anchors must be 2-5 word clean noun phrases, no "our". No external links to shopify.com or bigcommerce.com (competitor-domain rule); max 2 external, so cite platform facts in plain text with dates, or use developer.woocommerce.com / github.com (WooCommerce, allowed) for the 2 externals.

## 7. Suggested outline (Format D with question H2s)

H1: Shopify Plus vs BigCommerce Enterprise vs Custom WooCommerce: What to Choose When You Outgrow Your Platform
Summary (the 100-word answer), Introduction, TOC.
1. H2 Which platform should you choose when you outgrow your current one? (direct answer + 3-row mini decision table)
2. H2 Which limit did you actually hit? (H3s: checkout logic; API and sync throughput; catalog and variant complexity; B2B pricing and accounts; multi-store and markets)
3. H2 How do Shopify Plus, BigCommerce Enterprise and custom WooCommerce compare side by side? (main comparison table)
4. H2 What does each path cost in shape, not just price? (H3s: Plus flat plus variable fee; BC quote-based; Woo hosting+extensions+developers; what is not published)
5. H2 How much control do you give up for a managed platform? (checkout, API, code, data, security/PCI split)
6. H2 What does migration cost in time and risk? (SEO redirects, data mapping, integrations, timeline; link to migration pages)
7. H2 What team do you need after the move?
8. H2 When should you not replatform at all? (stay-and-fix checklist)
9. H2 People also ask (3 Qs)
10. H2 Conclusion
11. H2 Frequently asked questions (6-8)
H3 count: at least 6. Each H2 first sentence answers the question.

### Comparison table spec (Template N)
Columns: Criterion | Shopify Plus | BigCommerce top tier (Performance/Enterprise) | Custom WooCommerce. Add a "Source date" line under the table.
Rows (named criteria, only verified cells):
1. Pricing model: $2,300 (3-yr) / $2,500 (1-yr) per month, possible variable fee | Custom, not published in docs | Core free; hosting, extensions, developer
2. Third-party gateway fee: 0.2% | Open Payment Provider fee waived under contracted terms (self-serve plans pay it; rate not stated) | No platform fee; processor fees only
3. Checkout customisation: Advanced features and Functions in custom apps Plus-only | Checkout SDK for custom checkout; Optimized One-Page Checkout default | Full code control (plugin or theme)
4. API limits: 1,000 GraphQL points/s | Unlimited subject to terms (Performance); 150-450 per 30s on standard plans | No platform-imposed limit documented; limited by your hosting [phrase as "docs list none"]
5. Variants per product: 2,048, 3 options | 600 variants, 250 option values per option | Not verified, leave "depends on plugin and hosting" or omit row
6. Multi-store: up to 9 expansion stores | Multi-Storefront, up to 8 Stencil / 15 Catalyst, depends on plan | Multisite or plugins [unverified, mark as such or omit]
7. B2B: B2B on Basic and up; unlimited catalogs on Plus | B2B Edition (companies, quotes, invoices) | Plugins or custom; link to B2B portal post
8. Hosting and security: Shopify hosts, PCI Level 1 stated | BigCommerce hosts (SaaS) [infer; no page opened on security, omit if unsure] | You host and secure
9. Ownership/portability: leave blank or "not verified" - prefer omit
10. Team needed: lean / developer for custom apps | developer for B2B and API | developer plus ops (hosting, security)

## 8. Semantic term list (10-15, rule 4b)
replatforming, GMV, checkout extensibility, Shopify Functions, API rate limit, leaky bucket, variant limit, SKU, multi-storefront, B2B Edition, price lists, net terms, company accounts, HPOS, total cost of ownership, PCI DSS, headless, ERP integration, 301 redirects, managed vs self-hosted.

## 9. Competitor research status
Section 4c requires a separate `competitor-analysis-2026-11-19.md` with SERP positions and word counts. I did NOT build that (task scope was fact bank and uniqueness). I did one WebSearch pass each for BigCommerce API limits and Shopify Plus pricing: the pricing results were mostly agency blogs (elogic, aureatelabs, getkanal and similar) that cite Shopify, and agreed on $2,300/$2,500 but not on any variable-fee percentage. The analyzer or a follow-up pass must produce the competitor-analysis file before publish.

## 10. What I could not read
- bigcommerce.com/pricing (403): no BC prices.
- shopify.com pricing in USD (INR geolocation): USD standard plans not verified; Plus USD verified via Help Center.
- BigCommerce B2B Edition plan/price, multi-storefront plan mapping, support B2B guide (CSS error), developer.woocommerce.com security docs (404).
- virtina.com pages loaded via WebFetch with no 429.
