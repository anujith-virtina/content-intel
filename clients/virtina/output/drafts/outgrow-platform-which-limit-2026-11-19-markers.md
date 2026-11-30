---
title: "Shopify Plus vs BigCommerce Enterprise vs Custom WooCommerce: What to Choose When You Outgrow Your Platform"
client: virtina
date: 2026-11-19
topic: Choosing a next platform (Shopify Plus, BigCommerce Enterprise, custom WooCommerce) by the limit you hit
audience: Owners and ops leads of growing B2B and B2C stores on Shopify standard, BigCommerce standard, hosted WooCommerce, Wix or Volusion
stage: draft
slug: outgrow-platform-which-limit
brief: clients/virtina/output/briefs/outgrow-ecommerce-platform-2026-11-19.md
word_count: 3200
headlines:
  - "Shopify Plus vs BigCommerce Enterprise vs Custom WooCommerce: What to Choose When You Outgrow Your Platform"
  - "Outgrown Your Store Platform? Match the Limit You Hit to the Path That Removes It"
  - "Which Limit Did You Hit? Choosing Between Shopify Plus, BigCommerce Enterprise and Custom WooCommerce"
---


[FEATURED IMAGE]

[SUMMARY]

Pick the platform that removes the limit you hit, not the one with the biggest name. Shopify Plus suits a lean team that needs control over checkout. BigCommerce Enterprise suits stores that need heavy API volume, several storefronts, or built-in B2B.

Custom WooCommerce suits stores that must own their code and data, and can fund developers, hosting, and security. Stay put if a plugin, a cleanup, or better hosting fixes the problem. Figures come from vendor pages and docs, checked November 2026.

[INTRODUCTION]

Your store works. Then one thing stops it. A checkout rule you cannot change, a sync that lags, or a product with too many variants.

That moment is where most replatforming decisions start. It is also where most people compare brand names instead of limits.

This post maps each limit to the path that removes it. The paths are Shopify Plus, BigCommerce's top tier, and custom WooCommerce. BigCommerce sells that tier as Enterprise, and its support docs list it as the Performance plan (checked November 2026).

Every number comes from a vendor page or doc read in November 2026. Where a figure is not published, we say so.

We skip feature tours and B2B quote depth. Those live in other Virtina posts.

[TOC]

[H2: Which platform should you choose when you outgrow your current one?]

Choose by the limit you hit: Shopify Plus suits a lean team that needs checkout control. BigCommerce Enterprise suits heavy API volume and many storefronts. Custom WooCommerce suits teams that must own code and data.

A plugin conflict, slow hosting, or an unused plan feature may not need a move at all. That test gets its own section later.

[H3: What is the short answer by limit?]

[TABLE: Short answer by limit. Vendor pages and docs, checked November 2026.]
| Limit you hit | Path that removes it | What you add |
|---|---|---|
| Checkout logic | Shopify Plus | A fixed monthly fee, plus a possible variable fee |
| API volume, many storefronts, hosted B2B | BigCommerce Enterprise | A contract with no published price |
| Code and data ownership | Custom WooCommerce | Hosting, extensions, and developer hours |

Each path removes one kind of ceiling and adds one kind of cost. The rest of this post tests that claim against documented numbers.

[H3: When is none of the three the right move?]

Sometimes the limit sits inside your current plan, your hosting, or your theme. A plugin audit costs far less than a migration.

The do-nothing test later in this post covers that case.

Illustrative example: a store on a standard plan sees its ERP sync lag every afternoon. The cause is one heavy plugin, not the platform. A cleanup fixes it in days, while a migration would take months.

**Decision rule:** If you can name one limit, pick the path in the table. If you cannot, run the do-nothing test first.

[H2: Which limit did you actually hit?]

You hit one of five limits: checkout logic, catalog size, B2B rules, multi-store needs, or API throughput. Find yours before you compare prices.

Each H3 below shows what the three paths document for that limit. Where a source lists no figure, the text says so.

[H3: Is checkout logic the limit?]

Checkout logic is a limit on Shopify when you need more than standard customisation. Shopify's checkout extensibility help page says advanced checkout customisation is Plus-only.

Apps that change the information, shipping, and payment pages are also Plus-only, as is the Checkout Branding API. Custom apps that contain Shopify Functions need Plus. Public App Store apps with Functions work on any plan.

Timing matters here. Shopify required non-Plus stores to upgrade their Thank you and Order status pages by August 26, 2026. That date has passed.

On BigCommerce, the Checkout SDK lets you build your own checkout page in vanilla JavaScript. On custom WooCommerce, the code is yours, so checkout is a development task, not a plan gate.

**Decision rule:** If checkout rules are the wall, Plus or WooCommerce removes it. BigCommerce Enterprise removes it through the SDK.

[H3: Are catalog and variant caps the limit?]

Catalog caps are a limit when one product needs more variants or options than the platform allows. Shopify allows 2,048 variants and 3 options per product.

Plus-only Combined Listings add up to 3 more options. At 500,000 variants, non-Plus stores can add only 10,000 new ones a day by app or CSV. Shopify also notes that some themes and apps struggle past 100 variants.

BigCommerce allows 600 variants per product and 250 option values per option. Each Stencil storefront holds up to 250,000 products. Inventory locations run from 4 on Core to 100 on Performance.

The WooCommerce sources checked here publish no platform cap. Your limit there is hosting and plugin quality.

**Decision rule:** If one product needs more than 600 variants, Shopify's 2,048 ceiling is the higher one.

[H3: Are B2B rules the limit?]

B2B rules are a limit when buyers need company accounts, quotes, or custom pricing. Shopify offers B2B on Basic, Grow, Advanced, and Plus, with unlimited B2B catalogs on Plus.

BigCommerce's B2B Edition adds company accounts, sales quotes, invoice management, and user roles. BigCommerce docs say you enable it by installing the app and contacting support. They state no plan tier.

For a head-to-head on quotes, price lists, and company accounts, see this breakdown of [INTERNAL LINK: BigCommerce vs Shopify B2B | purpose: /shopify-or-bigcommerce-for-wholesale/]. This post does not repeat it.

**Decision rule:** If B2B is already on your current Shopify plan, you may not need Plus for it.

[H3: Is multi-store the limit?]

Multi-store is a limit when you run several brands, regions, or channels from one back office. Shopify Plus includes up to 9 expansion stores, and each live one needs a theme license.

Plus also lists up to 200 locations and up to 25 headless storefronts. BigCommerce Multi-Storefront sells through several storefronts, marketplaces, and POS from one catalog. Docs cap Stencil storefronts at 8 and Catalyst at 15, depending on plan.

We could not verify multi-store features for WooCommerce in the sources checked. Treat that as unconfirmed, not as a gap.

**Decision rule:** If you run many storefronts on one catalog, BigCommerce Enterprise documents that model most directly.

[H3: Is API or sync throughput the limit?]

API throughput is a limit when your ERP, PIM, or 3PL syncs fall behind. The platforms measure it in different units, so do not compare the numbers as equals.

Shopify's GraphQL Admin API uses points per second. Standard plans get 100, Advanced gets 200, Plus gets 1,000, and Shopify for enterprise gets 2,000. A single query cannot exceed 1,000 points.

BigCommerce's REST API counts requests. Core and Growth allow 20,000 an hour, or 150 per 30 seconds. Scale allows 60,000 an hour, or 450 per 30 seconds.

BigCommerce documents Performance as unlimited, subject to API terms. Its API page adds that infrastructure limits can still apply. WooCommerce's Store API docs list no rate limit, so your hosting sets the ceiling.

**Decision rule:** If sync lag is the wall, check your current tier's number first. A higher tier may clear it without a new platform.

[BODY IMAGE]
[H2: How do Shopify Plus, BigCommerce Enterprise and custom WooCommerce compare side by side?]

They differ most on checkout control, API ceilings, and who runs hosting. The table below puts the documented figures in one place.

[H3: What does the full comparison show?]

[TABLE: Shopify Plus, BigCommerce Enterprise and custom WooCommerce compared. Sources: vendor pages and docs, checked November 2026.]
| Criterion | Shopify Plus | BigCommerce Enterprise | Custom WooCommerce |
|---|---|---|---|
| Pricing model | $2,500 a month (1-year) or $2,300 (3-year); variable fee rate not published | Not published in the sources checked | Core free; hosting, extensions, and developer hours extra |
| Third-party gateway fee | 0.2% | Open Payment Provider fee waived under contracted terms; rate not stated | No platform fee; processor fees only |
| Checkout customisation | Advanced customisation and Functions in custom apps are Plus-only | Checkout SDK for a custom checkout page | Full code control |
| API limit | 1,000 GraphQL points per second | Unlimited subject to API terms (Performance); 150 to 450 requests per 30 seconds on lower plans | Not published; set by your hosting |
| Variants per product | 2,048 variants, 3 options | 600 variants, 250 option values per option | Not published |
| Multi-store | Up to 9 expansion stores | Multi-Storefront; up to 8 Stencil or 15 Catalyst storefronts, by plan | Not covered in the sources checked |
| B2B | B2B on Basic and up; unlimited catalogs on Plus | B2B Edition: companies, quotes, invoices | Plugins or custom build |
| Hosting and security | Shopify hosts; states PCI DSS Level 1 | Hosted platform | You host and secure |
| Team needed | Lean team; developer for custom apps | Developer for B2B and API work | Developer plus ops |

*Sources: vendor pages and docs, checked November 2026.*

[H3: How should you read the table?]

"Not published" means we found no figure on the vendor's pages. It does not mean the limit is zero or unlimited.

We left out vendor marketing claims, such as Shopify's cost and speed multiples. Those come from vendor-commissioned studies, not neutral tests.

Gross merchandise value (GMV) also matters here. A fixed fee weighs more on a $1M store than on a $30M store. A variable fee does the opposite.

**Decision rule:** Read the rows that match your limit first. Ignore the rest until those rows agree.

[H2: What does each path cost in shape, not just price?]

Plus is a fixed monthly fee. BigCommerce Enterprise is a contract with no published price. WooCommerce is hosting, extensions, and developer hours.

[H3: What does Shopify Plus charge?]

Shopify's Plus help page lists $2,500 a month on a 1-year term, or $2,300 on a 3-year term. Those are US figures, and Shopify marks them as subject to change.

Higher-volume stores might also pay a variable platform fee. Shopify does not publish the rate. Its pricing page lists a 0.2% fee on third-party payment providers for Plus.

[H3: What does BigCommerce Enterprise charge?]

BigCommerce does not publish a top-tier price in its documentation. We found no figure to quote, so we quote none.

Its docs do say the Open Payment Provider fee is waived for Performance stores under contracted terms. Self-serve plans pay it, and the page states no rate.

[H3: What does custom WooCommerce cost?]

WooCommerce core is free and open source under the GPL-2.0 license. [EXTERNAL LINK: WooCommerce's pricing page | url: https://woocommerce.com/pricing/ | target=_blank rel="noopener noreferrer"] puts hosting at about $25 to $350 a month. It puts extensions at about $29 to $299 a year each.

WooCommerce adds no fees of its own. Payment processors charge theirs.

Developer time is the largest variable. Typical price bands sit in the [INTERNAL LINK: WooCommerce development cost | purpose: /woocommerce-development-cost/] breakdown.

For fee detail between WooCommerce and BigCommerce, see [INTERNAL LINK: WooCommerce vs BigCommerce | purpose: /woocommerce-vs-bigcommerce/].

**Decision rule:** Price each shape against your revenue and app spend. Pick the one that stays smallest as you grow.

[BODY IMAGE]
[H2: How much control do you trade for a managed platform?]

On Shopify Plus and BigCommerce Enterprise, you trade code control for a vendor that runs hosting and updates. On WooCommerce, you keep the code and run everything yourself.

[H3: What do you give up on Shopify Plus?]

Checkout and Functions behaviour sits inside Shopify's extensibility model, not on your server. You build within that model.

In return, Shopify states PCI DSS Level 1 certification plus SOC 2 Type II and SOC 3 reports. Merchants still keep their own privacy-law duties. Teams that need custom apps on top often work with [INTERNAL LINK: Shopify development services | purpose: /platforms/shopify-development-services/].

[H3: What do you give up on BigCommerce Enterprise?]

BigCommerce is a hosted platform, so you customise through its open APIs and the Checkout SDK. You do not control the servers.

That model suits teams that want API access without running infrastructure. Teams that build against it often use [INTERNAL LINK: BigCommerce development services | purpose: /platforms/bigcommerce-development-services/].

[H3: What do you take on with custom WooCommerce?]

With custom WooCommerce, the site owner, not the platform, carries hosting, updates, and security. That is the price of owning your code and data.

For order volume, the [EXTERNAL LINK: HPOS documentation | url: https://developer.woocommerce.com/docs/features/orders/high-performance-order-storage/ | target=_blank rel="noopener noreferrer"] explains that High-Performance Order Storage keeps orders in dedicated tables. It became stable in WooCommerce 8.2 and is on by default for new stores. The docs make qualitative claims only, with no benchmark.

A [INTERNAL LINK: WooCommerce development company | purpose: /platforms/woocommerce-development-services/] can take over that hosting and update work.

**Decision rule:** If nobody on your team will own patching and uptime, managed wins.

[H2: What do migration time and risk look like?]

The main migration risks are lost URLs, mismatched data, and broken integrations, whichever platform you pick. The risk is highest in peak season.

[H3: Which parts of a replatform break most often?]

Four parts break most often. Old URLs lose rankings without 301 redirects. Customer and order history can map badly into a new data model.

Integrations with your ERP, PIM, 3PL, and tax tools need re-testing. Payment tokens and gateway settings need a plan too. We found no sourced failure rates, so we quote none.

A project plan and a tested redirect map decide the outcome more than the platform does.

[H3: How does the path change the risk?]

On Shopify Plus and BigCommerce Enterprise, you map data into a fixed model and use apps for gaps. On WooCommerce, you map data and also set up infrastructure and a performance baseline.

For a move to Shopify, [INTERNAL LINK: Shopify migration services | purpose: /shopify-migration-services/] cover the data transfer. For project planning across any platform, see [INTERNAL LINK: eCommerce replatforming | purpose: /ecommerce-replatform/].

The WooCommerce path adds work before launch. Someone must size the server, set caching, and record page speed before and after the move. That baseline shows whether the new store is faster or slower than the old one.

We quote no migration duration, because none of our sources publish one.

[H3: When should you schedule the cutover?]

Virtina recommends avoiding cutover within about 90 days of your peak season. This is a judgement call, not a sourced figure.

A launch in a quiet month leaves time to fix redirect gaps before traffic returns.

Keep the old store reachable during the first weeks. Compare order counts, search traffic, and error logs against the week before launch. Fix any gap while volume is still low.

**Decision rule:** If your peak is under 90 days away, schedule the cutover after it, not before.

[BODY IMAGE]
[H2: What team do you need after the move?]

Shopify Plus fits a lean team. BigCommerce Enterprise needs a developer for B2B and API work. WooCommerce needs developers plus ops cover.

[H3: Which roles does each path need?]

On Plus, a small team can run daily work inside the admin. You add a developer when you build custom apps or Functions.

On BigCommerce Enterprise, a developer handles B2B setup and API integrations. Day-to-day merchandising can stay with your own staff.

On WooCommerce, you need developers for the code and someone who owns hosting, patching, and backups. Without that owner, the free core becomes the costly choice.

[H3: Do headless and ERP work add staff?]

Headless setups raise the bar on every path. Shopify Plus lists up to 25 headless storefronts, and BigCommerce documents Catalyst storefronts. A custom front end means a front-end developer, whichever platform sits behind it.

ERP integration is the other hidden staffing need. Someone must own the mapping between your orders, inventory, and accounting system, and fix it when a sync fails.

**Decision rule:** Count the people who will own uptime and code. If the number is zero, pick a managed path.

[H2: When should you not replatform at all?]

Do not replatform when the limit is a plugin conflict, slow hosting, or an unoptimised theme. Those are fixes, not moves.

[H3: What is the do-nothing test?]

Skip the move if any of these apply:

- The limit is a plugin conflict or a slow host that a cleanup would fix.
- The feature is already unlocked on a plan you do not use yet. Shopify B2B, for example, starts on Basic.
- You cannot staff the destination platform.
- Revenue will not cover the new fees plus the project within 12 months. This is a judgement, not a sourced figure.
- Your peak season is within about 90 days. This is also a judgement.

For WooCommerce stores, a slow-store diagnosis often finds the cause before any migration is needed.

**Decision rule:** If any bullet matches, fix first and revisit the move next quarter.

[H2: How do you make the call in five steps?]

Name one limit, test a cheaper fix, and count your limits. Then price each shape and scope the move.

- Step 1. Name the limit you hit: checkout, API, catalog, B2B, or multi-store.
- Step 2. Check whether a plan, plugin, or hosting change fixes it.
- Step 3. Count how many of the five limits apply to you. The path that clears the most wins.
- Step 4. Price the shape of each path against your revenue and your team.
- Step 5. Ask a partner to scope the move before you sign anything.

If step 3 points to Shopify, [INTERNAL LINK: Shopify store development | purpose: /platforms/shopify-development-services/] covers the checkout and app work. If it points to BigCommerce, [INTERNAL LINK: BigCommerce experts | purpose: /platforms/bigcommerce-development-services/] cover the API and B2B setup.

**Decision rule:** If you cannot complete step 1 in one sentence, you are not ready to choose.

[H2: People Also Ask]

[H3: Is Shopify Plus worth it for a growing store?]

It is worth it when checkout logic is the limit you hit. Plus is the plan that unlocks advanced checkout customisation and Functions in custom apps.

It also lowers the third-party gateway fee to 0.2%. If you hit no Plus-only limit, a lower plan may serve you better.

[H3: Is BigCommerce Enterprise better than Shopify Plus for API-heavy stores?]

BigCommerce Enterprise documents unlimited API requests, subject to API terms, on its top plan. Shopify Plus documents 1,000 GraphQL points per second.

The units differ, so the numbers are not equal. Test your real sync load before you decide.

[H3: Can WooCommerce handle enterprise order volume?]

It can, if you run it on proper hosting. WooCommerce's HPOS stores orders in dedicated tables, which the docs describe as better for scale.

The docs publish no orders-per-hour benchmark. Your hosting and code quality set the real ceiling.

[H3: How long should you wait before replatforming?]

As a rule of thumb, Virtina suggests moving when the same limit blocks work for two quarters. This is a judgement, not a sourced figure.

If a cheaper fix exists, try it first. If none does, waiting only adds cost.

[H2: Conclusion]

You do not pick a platform by brand. You pick by the limit you hit. Each path removes one limit and adds a different cost.

Shopify Plus removes checkout limits for a lean team. BigCommerce Enterprise removes API and storefront limits in a hosted platform. Custom WooCommerce removes ownership limits for teams that can run it.

Before you move, run the do-nothing test. The best platform is the one that removes your limit, nothing more.

[H2: Frequently asked questions]

**How does Shopify Plus differ from BigCommerce Enterprise?**
Shopify Plus gates advanced checkout customisation and documents 1,000 GraphQL points per second. BigCommerce Enterprise documents unlimited API requests subject to terms, plus Multi-Storefront and B2B Edition. Both are hosted, so neither gives you server control.

**Is BigCommerce Enterprise the same as the Performance plan?**
BigCommerce's support docs list its top contracted tier as Performance, and the tier is still sold and searched as Enterprise. This post uses Enterprise for that top tier. Check BigCommerce's current plan page before you sign, since names can change.

**How much does Shopify Plus cost per month?**
Shopify lists $2,500 a month on a 1-year term, or $2,300 on a 3-year term, in the US. Higher-volume stores might pay an unpublished variable fee. Prices can change.

**Does BigCommerce publish its Enterprise price?**
Not in the documentation we checked. We found no top-tier price to quote. Ask BigCommerce for a written quote.

**Is WooCommerce free for enterprise stores?**
The core plugin is free and open source. You still pay for hosting, extensions, payment processor fees, and developer time. Budget the whole stack, not the free core.

**Do I need Shopify Plus to run B2B on Shopify?**
No. Shopify offers B2B on Basic, Grow, Advanced, and Plus. Plus adds unlimited B2B catalogs.

**When should I not replatform?**
Do not replatform when a plugin conflict, slow hosting, or an unused plan feature causes the limit. Also wait if you cannot staff the new platform or your peak season is near. Fix the cheaper problem first.

[AUTHOR BIO]
