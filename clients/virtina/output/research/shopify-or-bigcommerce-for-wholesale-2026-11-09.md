---
title: Research notes, BigCommerce vs Shopify for B2B (quotes, price lists, company accounts)
client: virtina
date: 2026-11-09
topic: BigCommerce vs Shopify for B2B, 11-row vendor-sourced comparison
audience: B2B ecommerce leaders and wholesalers choosing between two hosted platforms
stage: research
slug: shopify-or-bigcommerce-for-wholesale
---

# Research notes: Shopify vs BigCommerce for B2B

Date read for every vendor fact below: **2026-11-09** unless a different date is stated.

## 0. Read-first check and method (for the analyzer)

- Read: MUST-FOLLOW-RULES.md (all 12 sections), published-posts-inventory.md (first 497 of 1,386 lines; stale, last_updated 2026-09-09, so the live REST route was the source of truth), voice.md, audience.md, brand.md, trend brief top-1 section, and the five memory notes named in the task.
- ChatSKU is not mentioned anywhere in this file and must not appear in the post.
- Tool limits that matter:
  - The fetch tool returns a model-written extract of each page, not raw HTML. Quotes below are what the tool returned. Re-confirm any phrase you intend to print verbatim in a browser.
  - **bigcommerce.com marketing, pricing and blog pages returned HTTP 403 to the fetcher** (pricing, solutions/b2b, apps/b2b-edition, enterprise-pricing, plan-pricing-updates-2026, blog). **support.bigcommerce.com articles are JavaScript-rendered and returned only a "CSS Error" shell.** docs.bigcommerce.com (developer docs) worked.
  - Consequence: **BigCommerce plan gating and price lists by plan could NOT be read fresh from a vendor page.** Where I give a BigCommerce plan or price fact, it comes from a web-search summary of the vendor page, not a page read. Those lines are tagged `[SEARCH-SUMMARY, unverified]`.
  - shopify.com/pricing was geo-localised to INR in this environment. No US prices were readable on it.
- Competitor research under MUST-FOLLOW section 4c (top-5 ranking pages, word counts, weaknesses) was out of scope for this task (vendor pages only). It still has to be done and saved as competitor-analysis-2026-11-09.md before publish.

## 1. Headline finding (verified): Shopify B2B is no longer Plus-only

- Shopify B2B is on Basic, Grow, Advanced and Plus. It is not on Starter or Retail.
  - URL: https://help.shopify.com/en/manual/b2b (read 2026-11-09). Wording: "available on the Basic, Grow, Advanced, and Shopify Plus plans."
  - Same statement at https://help.shopify.com/en/manual/b2b/getting-started/plan-features and https://www.shopify.com/solutions/b2b (the latter adds "at no extra cost" and "no separate fee").
- Shopify's own announcement is dated **April 2, 2026**: https://www.shopify.com/news/b2b-for-all (read 2026-11-09). It extends native B2B to Basic, Grow and Advanced at no extra cost. Plus keeps full access.
- The post-April state is therefore confirmed on three Shopify pages. The trend brief's flag is resolved: it is true.
- Consequence: Virtina post 40578 H2 "Do I need Shopify Plus for B2B?" and several other Virtina claims are stale (see section 5).

### Shopify B2B by plan, from the vendor's plan-features table
Source: https://help.shopify.com/en/manual/b2b/getting-started/plan-features, read 2026-11-09. No date or "updated" note on the page.

| Feature (Shopify's naming) | Basic | Grow | Advanced | Plus |
|---|---|---|---|---|
| Companies, Company locations | Yes | Yes | Yes | Yes |
| Location-level permissions (location admin, ordering only) | Yes | Yes | Yes | Yes |
| Active catalog assignments to active B2B markets | 3 | 3 | 3 | Unlimited |
| Direct company catalogs (assigned to a company or location) | No | No | No | Yes |
| Quantity rules (minimum, maximum, increment) | Yes | Yes | Yes | Yes |
| Quantity price breaks | Yes | Yes | Yes | Yes |
| Net terms, Payment reminders, ACH (US only), Vaulted credit cards | Yes | Yes | Yes | Yes |
| Deposit requirements (companies and draft orders) | No | No | No | Yes |
| Partial payments, Payment requests per fulfillment | No | No | No | Yes |
| Draft order to invoice, Checkout to draft, Easy reorders, PO numbers | Yes | Yes | Yes | Yes |
| Contextual checkout and storefront (Shopify Markets) | No | No | Yes | Yes |
| Sales staff permissions | No | Yes | Yes | Yes |
| Trade theme, Quick order list | Yes | Yes | Yes | Yes |
| Shopify Flow (using B2B objects) | Yes | Yes | Yes | Yes |

Plan-limit notes (verified):
- The 3-assignment limit counts each active B2B market a catalog is assigned to. One catalog on two markets counts as two (https://help.shopify.com/en/manual/b2b/catalogs).
- Moving up to Advanced does not add catalogs.
- Abandoned checkouts for B2B are off by default and unavailable outside Plus (https://help.shopify.com/en/manual/b2b/checkout-and-orders).

## 2. The 11 rows

For each row: what each vendor documents (with URL), then fit and native gaps. "Virtina read" lines are inference from the verified facts, for the analyzer to confirm or soften.

### Row 1. Plan needed for B2B today

**Shopify (verified).** See section 1. Cheapest entry is Basic. Plus is only needed for unlimited catalogs, direct company catalogs, deposits, partial payments and per-fulfillment payment requests.

**BigCommerce (NOT verified from a vendor page).**
- Docs overview says B2B Edition is enabled by installing the B2B Edition app, then contacting support. It states no plan requirement. URL: https://docs.bigcommerce.com/developer/docs/b2b-edition/getting-started/overview.md (read 2026-11-09).
- Developer sandbox is free (same page).
- The "Plan: B2B Developer" label on the course page is a course label, not a plan requirement (https://docs.bigcommerce.com/developer/learn/courses/b2b-core/overview/intro-to-b2b-edition).
- `[SEARCH-SUMMARY, unverified]` The B2B Edition app page describes it as taking the Enterprise plan further. Plan-name changes effective June 1, 2026: Standard/Plus/Pro/Enterprise became Core/Growth/Scale/Performance. A BigCommerce article says native B2B functionality is on Plus, Pro and Enterprise. A marketplace listing shows a $500 recurring fee in one search result and "contact us" in another. These disagree. **Do not print any of them.**
- `[SEARCH-SUMMARY, unverified]` Commerce.com's Q1 2026 10-Q (sec.gov) is reported to say B2B Edition features moved into the core control panel. I could not read it (the Q2 filing text I fetched did not reach Item 2).
- Action for the orchestrator: a human should read bigcommerce.com/pricing and the B2B Edition app page in a browser and record (a) which plan tiers can run B2B Edition, (b) whether it is a paid add-on, (c) which tier unlocks Price Lists. Until then the post says "see the BigCommerce pricing page" for plan gating.

**Fit / gaps.** Shopify is the lower-friction start: B2B is switched on within a plan the merchant may already hold. BigCommerce B2B Edition is provisioned through BigCommerce, not self-switched, and its plan gating is unconfirmed.

### Row 2. Company accounts, locations, hierarchy, roles

**Shopify (verified).**
- Definitions (https://help.shopify.com/en/manual/b2b/getting-started/terminology): a company is the parent of one or more company locations; a location is the business being sold to; each location can carry its own catalogs, payment terms, checkout options and shipping addresses. The buyer is a B2B customer (a contact managed as a customer under the company).
- Buyers sign in by email plus a 6-digit code, no password. Customer accounts must be on; legacy customer accounts cannot be used for B2B (https://help.shopify.com/en/manual/b2b/customer-login-and-accounts).
- Buyer roles documented: **Location admin** and ordering-only (the plan table lists both; the login page names only Location admin).
- Hierarchy: the docs describe company, then location. I found no parent-child company hierarchy and no stated numeric limit for companies or locations (https://help.shopify.com/en/manual/b2b/companies-and-customers).
- Self-serve registration: company account requests via Shopify Forms; the form creates a company, location and customer, and cannot add to an existing company. New companies cannot order or see B2B prices until approved, unless a Flow template auto-approves (https://help.shopify.com/en/manual/b2b/companies-and-customers/company-account-requests).

**BigCommerce B2B Edition (docs verified).**
- Features list: company accounts, sales quotes, invoice management for POs on net terms, user roles for buyers and backend staff, Super Admins and Sales Staff (https://docs.bigcommerce.com/developer/docs/b2b-edition/getting-started/overview.md).
- Hierarchy: up to 5 layers per organization and a maximum of 500 companies per hierarchy (https://docs.bigcommerce.com/developer/api-reference/rest/b2b/management/company/companies, read 2026-11-09). Docs changelog says hierarchies are on by default for new B2B Edition stores (https://docs.bigcommerce.com/developer/changelog/2025/3/20; the page gave no date for the entry beyond the URL).
- `[SEARCH-SUMMARY, unverified]` One BigCommerce marketing page reportedly says 6 levels. Trust the docs figure of 5 and do not print 6.
- Buyer Portal supports multiple company users, user roles, shared address book, shopping lists, quoting, invoice management, quick order, Super Admin masquerade and company hierarchy (https://docs.bigcommerce.com/developer/learn/courses/b2b-buyer-portal/overview/intro-to-the-buyer-portal).
- Staff-side user types: Sales Representative, Administrator, Store Owner, Sales Staff flag. Super Admin uses a Masquerade feature to act in the buyer portal (https://docs.bigcommerce.com/developer/learn/courses/b2b-core/users/user-types).
- Buyer roles Admin, Senior Buyer, Junior Buyer plus custom roles: `[SEARCH-SUMMARY, unverified]` from the support article, which would not render. The docs course page I fetched does not mention Senior or Junior Buyer. Virtina's own post 39962 says Junior Buyers can request quotes and submit shopping lists for approval, so the claim is consistent with the sibling post but not primary-confirmed today.
- Company accounts are separate from customer groups: price lists reach a company only through a customer group assigned to it (https://docs.bigcommerce.com/developer/learn/courses/b2b-core/company/company-entities).

**Fit / gaps.** BigCommerce is the better fit for multi-level buyer organizations (5-layer hierarchy, 500 companies, Super Admin masquerade). Shopify's model is flatter (company with locations) and cannot nest companies per the docs I read. Shopify is simpler to run when each buyer is one company with a few ship-to locations.

### Row 3. Price lists, catalogs, customer-group pricing

**Shopify (verified).**
- Catalog = set of products plus pricing for B2B companies. Terminology page treats "price list" as an alternative term for a catalog (https://help.shopify.com/en/manual/b2b/getting-started/terminology).
- Catalogs can include or exclude products, adjust prices by percentage and set fixed prices. They attach to a B2B market, or directly to company locations on Plus only (https://help.shopify.com/en/manual/b2b/catalogs).
- Rollout scheduling works only for market catalogs, not company-assigned ones (same page).
- If a buyer qualifies for several catalogs with the same product, the lowest listed price applies (https://shopify.dev/docs/apps/build/b2b/start-building). The developer docs expose Catalog, PriceList and Publication objects.
- No "customer group" concept appears in the B2B docs I read. Shopify prices by catalog attached to a market or company location.

**BigCommerce (docs verified).**
- Price list = collection of price records; a record overrides price for one variant. If no record exists, catalog price applies (https://docs.bigcommerce.com/docs/store-operations/pricing/price-lists).
- Price lists can be associated with a customer group in the control panel, and by API with channels and groups. Bulk pricing tiers can be attached to a price record. Variant price records override product-level bulk pricing in the cart. Bulk upsert handles up to 1,000 records per call, one at a time.
- Plan requirement for price lists: **not stated on the docs page.** `[SEARCH-SUMMARY, unverified]` pricing page lists Price Lists on higher tiers; sources conflict. Virtina post 43728 says Performance. Treat as unverified.
- Customer groups can control pricing and the viewable catalog (company-entities page above).

**Fit / gaps.** BigCommerce is the better fit for SKU-level negotiated pricing at scale, channel plus group precedence and large CSV or API price loads. Shopify is the better fit when pricing is a percentage or fixed adjustment per catalog and the buyer base is modest. Shopify cannot (per the pages read) assign more than 3 market-catalog assignments below Plus or attach a catalog straight to one company outside Plus.

### Row 4. Quotes workflow

**Shopify (verified: no native quote object in the vendor pages I read).**
- Shopify's B2B landing page does not use the word "quote". Closest features: "Checkout to draft" and draft orders (https://www.shopify.com/solutions/b2b).
- To quote a negotiated price, set a custom price on a draft-order line item. Locked prices keep a quoted price in place. Send the invoice from Orders > Drafts (https://help.shopify.com/en/manual/b2b/checkout-and-orders/draft-orders).
- A company location can be set to "Submit all orders as drafts for review"; buyers then see a "Submit for approval" button at checkout and the order sits in Drafts until staff create it or the buyer pays the invoice (same page).
- Shopify's own enterprise article (updated 14 Oct 2026) says it has no dedicated quote feature and points to draft orders (https://www.shopify.com/za/enterprise/blog/b2b-on-shopify).

**BigCommerce B2B Edition (docs verified).**
- Sales quotes are a named B2B Edition feature (overview page above). Buyers can request quotes from the Buyer Portal.
- Quote API ("Request for Quote") has seven statuses: New, In Process, Updated by customer, Ordered, Expired, Archived, Draft. A quote becomes an order when bought from the storefront or manually converted. Quotes can carry expiration dates and custom line-item pricing, with discounts optionally hidden (https://docs.bigcommerce.com/developer/api-reference/rest/b2b/management/quotes.md).
- Quote templates control the email and attached PDF; sales rep name, email and phone variables exist (https://docs.bigcommerce.com/developer/docs/b2b-edition/admin/quote-templates.md).
- Docs changelog: B2B GraphQL `quoteUpdate` mutation accepts an optional `uuid` as of October 30, 2026 (https://docs.bigcommerce.com/developer/changelog).
- Webhooks exist for quote created, updated, statusUpdated and deleted (section on row 9).

**Fit / gaps.** BigCommerce B2B Edition is the better fit when quoting is a core sales motion (buyer-initiated request, rep edit, expiry, buyer acceptance, PDF). Shopify suits teams that negotiate off-platform and need to issue a priced draft invoice. Shopify cannot natively do buyer-initiated quote requests with an accept-and-convert lifecycle (per the pages read); apps fill the gap.

### Row 5. Payment terms, net terms, invoicing, deposits

**Shopify (verified).**
- Net 7, 15, 30, 45, 60, 90, counted from the day the order is placed. Set per company location, or for all locations at once (https://help.shopify.com/en/manual/b2b/payment-terms).
- Deposits can be required on company locations and draft orders; the order then shows "Partially paid". **Plus only.** Deposit is calculated on the subtotal, excluding tax and shipping (payment-terms and draft-orders pages).
- Net terms, payment reminders, ACH (US only) and vaulted cards are on all four plans (plan-features table).

**BigCommerce (docs partly verified).**
- Invoice management covers purchase orders paid on net terms. Buyers view and pay invoices in the Buyer Portal (overview page).
- Payments API manages enabling and disabling payment methods per company; company credit and payment-on-terms must be enabled at store level before their API paths work (https://docs.bigcommerce.com/developer/api-reference/rest/b2b/management/payment.md). The page does not describe term values or credit fields.
- Invoice creation by API; the docs list invoices, payments and logging external payments as Management API capabilities (https://docs.bigcommerce.com/developer/docs/b2b-edition/getting-started/about-our-apis.md).
- `[SEARCH-SUMMARY, unverified]` The support article reportedly lists Due on receipt, Net 5, 15, 30, 45, 60; says credit is a cap on PO order value, not a running balance; and says tracking usage needs the Payments API or an ERP. The article would not render, so do not print these without a browser read.

**Fit / gaps.** Shopify wins on simplicity of terms and a wider verified term list (to Net 90), and deposits on Plus. BigCommerce wins when invoices, partial invoice payment and an invoice portal are central. Shopify cannot require deposits or take partial payments below Plus. BigCommerce's credit control, if the unverified support-page summary holds, is a PO cap, not live credit usage.

### Row 6. Quick order, reorder, CSV and bulk order

**Shopify (verified, and it contradicts a Virtina post).**
- "Quick order list" and "Easy reorders" are on all four plans (plan-features table). The store-customization page lists a "Adding the quick order list to your theme" sub-page and a Trade theme built for B2B (https://help.shopify.com/en/manual/b2b/store-customization). The Horizon theme is also compatible with B2B features (same page).
- Shopify's B2B landing page names "Quick bulk ordering" (https://www.shopify.com/solutions/b2b).
- I found no native CSV upload in the Shopify pages read. A search for it returned only third-party apps.
- Virtina post 43753 says Shopify documents no buyer quick order form. That is wrong against today's vendor pages.

**BigCommerce (docs verified).**
- Buyer Portal lists "Quick order by SKU or previously purchased" and shopping lists (course page above).
- `[SEARCH-SUMMARY, unverified]` CSV upload for bulk order; the CSV import and export article (not renderable) reportedly covers company, address and staff imports and notes quotes, orders and invoices export but not import. Post 43753 also could not confirm the buyer CSV format.

**Fit / gaps.** Both have a native quick order surface. Shopify's depends on the theme. BigCommerce's lives in the Buyer Portal and also offers saved shopping lists. Bulk CSV for buyers is not confirmed natively on either from a primary page.

### Row 7. MOQ, pack sizes, volume pricing

**Shopify (verified).** Quantity rules: minimum, maximum and increment, plus quantity price breaks, on all plans (plan-features table). The catalogs help page describes quantity rules as limits on items per order and volume pricing as price breaks at set quantities in the same order (https://help.shopify.com/en/manual/b2b/catalogs/quantity-rules). Pack size is expressed through the increment. Shopify's sub-page does not detail mechanics, so figures like "up to 10 price breaks" (stated in post 43753) are **unverified** by me.

**BigCommerce (docs verified for product fields).**
- Product fields `order_quantity_minimum` ("minimum quantity an order must contain") and `order_quantity_maximum`; the product create reference lists no increment or pack-size field (https://docs.bigcommerce.com/developer/api-reference/rest/admin/catalog/products/create-product).
- Bulk pricing tiers on products and on price records (price-list docs).
- Whether B2B Edition adds increment or case-pack rules: not found. **Unverified.**

**Fit / gaps.** Shopify is the better fit for case-pack and increment rules (a documented increment rule on every plan). BigCommerce natively covers minimum and maximum per product but, per the reference I read, no increment field, so pack-size enforcement likely needs custom logic or an app.

### Row 8. Checkout approvals and purchasing permissions

**Shopify (verified).**
- Per-location "Submit all orders as drafts for review" is the approval gate (draft-orders page; label confirmed on the checkout-settings page).
- Roles: location admin and ordering-only; sales staff restrict to assigned locations (plan-features table, sales-staff page).
- Free Checkout Blocks app can set minimum and maximum order subtotals (https://help.shopify.com/en/manual/b2b/checkout-and-orders).
- Shopify's enterprise article (updated 6 Nov 2026) says approval logic comes from company roles, not automated routing (https://www.shopify.com/in/enterprise/blog/b2b-ecommerce-website-development).

**BigCommerce.**
- Buyer-side approvals through shopping lists: Junior Buyer submits, Senior Buyer approves `[SEARCH-SUMMARY, unverified]`; consistent with Virtina post 39962.
- Docs verified: Buyer Portal lists user roles; custom-role claims unverified.
- No multi-step approval chain found in docs read.

**Fit / gaps.** Neither platform documents a multi-level spend-limit approval chain natively. BigCommerce's role split (buyer proposes, senior buyer approves) is closer to a buyer-side approval. Shopify's gate is seller-side review of every order from a location.

### Row 9. ERP, punchout, API, webhooks

**Shopify.**
- B2B objects in the Admin GraphQL API: Company, CompanyLocation, CompanyContact, Catalog, PriceList, Publication, DraftOrder (https://shopify.dev/docs/apps/build/b2b/start-building and https://shopify.dev/docs/apps/build/b2b).
- shopify.dev says apps need a plan that supports B2B. The /apps/build/b2b page also says access to B2B resources is limited to dev stores, Shopify Plus Partners using a Plus dev store, and affiliates. That wording conflicts with the all-plans announcement, so the developer page may lag. **Flag, do not print.**
- B2B does not support subscriptions, pre-orders or try before you buy (shopify.dev/docs/apps/build/b2b).
- Webhook topics `companies/create` and `company_locations/create|update|delete` exist `[SEARCH-SUMMARY of shopify.dev, unverified]`; I found no catalog webhook topic.
- ERP: Shopify's help page says syncs run through direct integrations built by Shopify Partners for ERP, accounting, PIM and 3PL systems (https://help.shopify.com/en/manual/b2b/reports-and-automations/integrations). Shopify's enterprise article (14 Oct 2026) names a Global ERP Program and lists NetSuite, Acumatica and Brightpearl in text and a longer list in the FAQ.
- Punchout: no native punchout. Shopify's own enterprise article (updated 6 Nov 2026) says it is supported through partner integrations.

**BigCommerce B2B Edition (docs verified).**
- APIs: REST Management V3 (server to server), GraphQL Storefront (recommended for the Buyer Portal), REST Storefront (legacy). Rate limit 150 requests per minute across all integrations (https://docs.bigcommerce.com/developer/docs/b2b-edition/getting-started/best-practices.md).
- Auth change: as of September 30, 2025, B2B `authToken` is deprecated for server-to-server in favour of `X-Auth-Token` plus `X-Store-Hash` (about-our-apis page).
- 19 webhook events: company, company user, address, super admin and quote events. B2B Edition does not support custom webhook events (webhooks reference and best-practices page).
- Orders API can assign pre-existing orders to a company (https://docs.bigcommerce.com/developer/api-reference/rest/b2b/management/orders.md).
- Punchout: docs I read contain no native punchout. `[SEARCH-SUMMARY, unverified]` a BigCommerce page lists punchout among B2B Edition features and a PunchOut2Go partnership.
- The docs do not mention ERP by name. Capabilities that support ERP sync (invoices, payments, quotes, orders) are in the Management API.

**Fit / gaps.** BigCommerce is the better fit for ERP-driven B2B: invoice, payment, quote, order and company endpoints sit in one B2B API with webhooks. Shopify is the better fit when the ERP vendor already ships a Shopify connector. Neither has native punchout in the pages read.

### Row 10. Sales rep and assisted-order tools

**Shopify (verified).** Sales managers control which reps work with which locations; reps see only assigned locations and records. Staff place phone, email and in-person orders via draft orders, then send an invoice for the buyer to review. Each location can have up to 10 assigned staff. Sales staff permissions start on Grow (https://help.shopify.com/en/manual/b2b/sales-staff). I did not find a "log in as buyer" feature.

**BigCommerce (docs verified).** Sales Staff see only companies, orders and quotes assigned to them. Super Admin can masquerade into the buyer portal of assigned companies; only that role can (user-types course page). Sales Staff are assigned to companies in the Management API.

**Fit / gaps.** BigCommerce is the better fit when reps must shop inside the buyer's account (masquerade). Shopify's model is draft orders on the buyer's behalf with location-scoped staff permissions. Shopify does not document buyer impersonation in the pages read.

### Row 11. Cost model and fees (no prices quoted; see vendor pages)

**Shopify.**
- B2B itself carries no separate fee: "no separate fee" (https://www.shopify.com/solutions/b2b; same statement in the news post).
- Plan structure: Basic, Grow, Advanced, Plus. Pricing page: see https://www.shopify.com/pricing. It localised to INR in this environment, so no US figure was read there.
- Third-party payment provider fee row on the pricing page (India-localised read, 2026-11-09): 2% Basic, 1% Grow, 0.6% Advanced, 0.2% Plus. Shopify Payments card rates are not on that page. Confirm on the US page before printing.
- Optional dated US prices, if the analyzer needs them: Shopify's enterprise article "Updated on 14 Oct 2026" lists Basic $29, Grow $79, Advanced $299 per month (lower tiers billed yearly) and Plus from $2,300 per month (https://www.shopify.com/za/enterprise/blog/b2b-on-shopify). Attribute and date these if used. Virtina's own pages already print Plus at $2,300 on a three-year term (post 31360, updated 29 Oct 2026).
- Apps: quote, bulk order and punchout apps cost extra. Do not print app prices.

**BigCommerce.** **See the vendor pricing page.** I could not read it (403). Unverified search summaries mention the June 1, 2026 rename and plan prices, a Performance tier "from $1,499" and an annual-billing discount; do not print. B2B Edition cost: see the vendor pricing page or ask BigCommerce.

**Fit / gaps.** Shopify B2B cost is mostly the plan you already pay for, plus apps for gaps. BigCommerce cost depends on the plan tier and any B2B Edition fee, which I could not confirm. State plainly in the post that BigCommerce's B2B plan gating should be confirmed with BigCommerce before budgeting.

## 3. Vendor feature naming (use these exact terms)

| Shopify | BigCommerce |
|---|---|
| Shopify B2B | B2B Edition (also called B2B Edition app; docs say "enterprise-level B2B functionality") |
| Companies, Company locations, B2B customer (contact) | Company accounts, Company users, Account hierarchy |
| Catalogs (price list is an alternate term), B2B markets | Price lists, Customer groups, Channels |
| Draft orders, Checkout to draft, "Submit all orders as drafts for review" | Sales quotes (API: Request for Quote), Quote templates, CPQ `[search-summary]` |
| Net terms, Deposit requirements, Partial payments | Invoice management, Payments (company credit, payment on terms) |
| Quick order list, Easy reorders, Trade theme | Buyer Portal, Quick order, Shopping lists |
| Sales staff permissions, Sales managers, Sales representatives | Sales Staff, Super Admin, Masquerade |
| Shopify Flow, Shopify Forms (company account requests) | Management API, GraphQL Storefront API, webhooks |

## 4. Conflicts between vendor sources and open verification items

1. Shopify theme editor customization by customer type: "available only on the Shopify Plus plan" (store-customization page) versus "available on the Advanced and Plus plans" (company-account-requests page). The second concerns hiding content from non-logged-in visitors. Do not print a plan for this.
2. shopify.dev says B2B resources are limited to dev stores and Plus Partners. Help Center and the April 2026 news say all four plans. Likely lagging developer wording. Do not cite the dev line.
3. Shopify ERP connector lists differ between body and FAQ of the 14 Oct 2026 article.
4. BigCommerce hierarchy: docs say 5 layers. A marketing page reportedly says 6 (search summary only). Use 5 with the docs URL.
5. BigCommerce B2B Edition cost: $500 recurring in one search result, "contact us" in another. Unresolved. Do not print.
6. **UNVERIFIABLE here, needs a human in a browser:** BigCommerce plan gating for B2B Edition and Price Lists, B2B Edition price, buyer roles (Senior/Junior Buyer) primary page, payment-term values and credit-cap behavior, CSV bulk upload, native punchout. All affected rows are marked above.
7. Fetch-tool extracts are summaries. Any quote you print should be re-read on the vendor page.
8. The Shopify "Spring '26 Edition" label used in Virtina post 31360 was not found on the Shopify pages I read; the confirmed date is the April 2, 2026 news post. Prefer "April 2026".

## 5. Uniqueness audit input (live WP routes, read 2026-11-09)

Method: virtina.com/wp-json/wp/v2/posts?include=ID and pages?include=ID, fetch tool. Posts 29137 and 36721 hit 429 once and succeeded on retry.

### Nearest posts and pages: headings and overlap

**29137, `ecommerce-platforms-comparison`** (modified 2026-09-29). H2 list includes "BigCommerce vs Shopify: Which Is Better in 2026?" and "Magento vs Shopify". Its BigCommerce-vs-Shopify section covers plan prices, fees, sales limits, app ecosystem, and says only that BigCommerce has more native B2B features. **Overlap: general plan prices and fee claims. Do not repeat.** Gap it leaves: all 11 B2B rows. Stale: Magento-vs-Shopify table says Shopify B2B is "Built into Shopify Plus". Also states identical Shopify and BigCommerce monthly plan prices (not verified by me against a vendor page).

**42692, `ecommerce-platforms-for-food-and-beverage-businesses`** (modified 2026-11-05). H2 "How do the four platforms compare for food and beverage B2B?" with H3s "2. BigCommerce B2B Edition" and "4. Shopify Plus". Claims Shopify Plus has native B2B tools, limited quantity rules and no native quotes; BigCommerce B2B Edition has company accounts with buyer roles, shared price lists, quotes, quick order pads and an invoice portal. **Overlap: the Shopify-no-quotes point and the BigCommerce feature list (8-gram risk).** Stale: treats Shopify B2B as a Plus feature.

**40578, `b2b-on-existing-shopify-store`** (modified 2026-09-29). H2s: "Can I run B2B and B2C on the same Shopify store?", **"Do I need Shopify Plus for B2B?"**, Path A (Shopify Plus B2B) with H3s Company Profiles and Locations, Personalized Pricing and Catalogs, B2B Checkout and Payments, Automation with Shopify Flow; Path B (Standard Plan plus App Stack) with H3s on customer tags, tiers, bulk ordering and quote requests, wholesale registration funnel. **Stale claims (checked against the 2026-11-09 plan-features table):**
- The "Do I need Shopify Plus" section answers "Not always" and says Plus "includes built-in B2B tools". Today the answer is "No for core B2B": Basic, Grow and Advanced include it.
- Body claims Plus-only: Company Profiles with locations, customer-specific catalogs and native price lists, native net terms, PO fields, vaulted cards, native MOQ rules, Flow. Per Shopify, companies, locations, net terms, PO numbers, vaulted cards, quantity rules and Flow with B2B objects are on all four plans. Truly Plus-only: unlimited catalogs, direct company catalogs, deposits, partial payments, per-fulfillment payment requests.
- FAQ says standard plans need an app or Draft Orders for net terms. Stale.
- Path B calls the plans "Basic, Shopify, or Advanced". The middle plan is now Grow.
- Native tax exemption on company locations: not checked by me.
- **Recommend a refresh of 40578, and a note to the orchestrator that the new post should not contradict it while the refresh is pending (or refresh first).**

**39962, `bigcommerce-b2b-edition-setup-quick-wins`** (modified 2026-10-15). H2s: Why Does BigCommerce B2B Edition Work?, Activating B2B Edition in Your Store, Getting Your Owner Credentials, Exploring the B2B Edition Control Panel, Setting Up System User Accounts, People Also Ask, How Do You Set Up Buyer Accounts?, How Do You Configure B2B Checkout?, Conclusion, FAQ. Says existing Enterprise stores must contact their Customer Success Manager to enable it. **Overlap: activation and role setup. Plan wording conflicts with the 2026 rename (Enterprise is now Performance per search summary), flag.** No Shopify content.

**36721, `shopify-vs-woocommerce`** (modified 2026-10-15). H2s are cost, ease, control, SEO and AI search, scale, choice, switching. No wholesale or B2B section. Prints Plus "From $2,300/month". **Overlap: none on B2B.**

**Related posts surfaced during fetches (not on the task list):**
- 31360, `shopify-plus-features`, updated 29 Oct 2026. Has H2 "What built-in B2B features does Shopify Plus offer?" with H3s Company profiles, Price lists and volume discounts, Flexible payment terms, Self-service B2B portals, Quick order tools, B2B workflows with Shopify Flow. It already says core B2B is on every plan since April 2026 and Plus adds unlimited catalogs, direct company catalogs, deposits and partial payments. **Closest Shopify-side overlap and it agrees with the vendor pages. The new post should link to it, not restate it.**
- 43753, `quick-order-form-line-checks`: H3 "What about Shopify B2B?" and "Where does BigCommerce B2B Edition stand?". **Stale: says Shopify documents no buyer quick order form.** Also prints "up to 10 price breaks" and "Shopify Scripts ended 28 August 2025", which I did not verify.
- 43728, `woocommerce-vs-bigcommerce`: row "B2B tools". Says price lists need Performance and customer groups start at Growth. Unverified by me.

**Pages:**
- 10168, `bigcommerce-development-services`, live URL /platforms/bigcommerce-development-services/. Commercial page. H1 "BigCommerce Development Company in the USA". Mentions B2B Edition development only as a service. No plan or feature claims. No overlap.
- 41866 and 10158: both resolve to Shopify Development Services. 10158 is at /platforms/shopify-development-services/; 41866 reports /shopify-development-services/ and the fetch of that path returned the same title as the /platforms/ page, so treat it as a redirect or duplicate and link the /platforms/ form. 41866 H2 "Shopify Plus: Enterprise-Grade Configuration" lists B2B catalogs with customer-group pricing and net-term checkout as Plus configuration work. **Stale on Plus gating, and Shopify has no customer-group pricing in B2B docs.** 10158 has a blog list pointing at 31360 and 40578 and quotes plan prices of $29 to $299.
- 30546, `b2b-ecommerce-development`. H2 "B2B platform comparison: which fits your business?" (4-platform table). Row text: "Companies, catalogs and payment terms on Plus" for Shopify and "Customer groups, price lists and quotes in B2B Edition" for BigCommerce. **Stale on Shopify.** Also covers punchout and ERP integration as headings; no vendor-specific plan claims.
- Pages sweep: no page owns "BigCommerce vs Shopify B2B".

### The five checks (preliminary; analyzer to finalise)
- CHECK 1 title: proposed title "BigCommerce vs Shopify for B2B: which handles quotes, price lists and company accounts?" shares "BigCommerce vs Shopify" with the 29137 H2, not with a post title. No post title found sharing 3 consecutive content words. PASS (borderline on the H2).
- CHECK 2 slug: `shopify-or-bigcommerce-for-wholesale` shares at most one content word each with `shopify-vs-woocommerce`, `woocommerce-vs-bigcommerce`, `bigcommerce-b2b-edition-setup-quick-wins`, `b2b-on-existing-shopify-store`, `shopify-plus-features`, `wholesale-marketplaces-ranked-by-traffic`. No two-word overlap found against slugs I saw. Full-slug-list check pending (inventory stale).
- CHECK 3 keyword: "bigcommerce vs shopify" is the wording of a 29137 H2 but is not a focus keyword or slug. PASS with a note.
- CHECK 4 angle: no live post or page runs the 11-row B2B head-to-head. PASS.
- CHECK 5 cluster: platform-comparison and B2B-platform clusters have 5+ properties (29137, 43728, 36721, 42692, 40578, 39962, 31360, 30546). **Saturated.** Justification: the only unclaimed lane is a vendor-sourced B2B feature row comparison of exactly these two platforms, with a verdict by buyer type.

### Live internal URLs worth linking (fetched 2026-11-09; the fetch tool follows same-host redirects and does not expose status codes, so "loaded" means no error was returned; a 301 cannot be ruled out except where noted)
| URL | Loaded | Notes |
|---|---|---|
| https://virtina.com/b2b-on-existing-shopify-store/ | Yes | 40578, title "Shopify B2B: Run B2B and B2C on One Shopify Store". Stale; link only after refresh or with care |
| https://virtina.com/shopify-plus-features/ | Yes | 31360, current, best Shopify-side link |
| https://virtina.com/bigcommerce-b2b-edition-setup-quick-wins/ | Yes | 39962 |
| https://virtina.com/ecommerce-platforms-comparison/ | Yes | 29137 |
| https://virtina.com/ecommerce-platforms-for-food-and-beverage-businesses/ | Yes | 42692 |
| https://virtina.com/quick-order-form-line-checks/ | Yes | 43753 (stale on Shopify) |
| https://virtina.com/woocommerce-vs-bigcommerce/ | Yes | 43728 |
| https://virtina.com/shopify-vs-woocommerce/ | Yes | 36721 |
| https://virtina.com/platforms/bigcommerce-development-services/ | Yes | page 10168; CTA target |
| https://virtina.com/platforms/shopify-development-services/ | Yes | page 10158; CTA target. `/shopify-development-services/` returned the same page, probably a redirect, so use the /platforms/ form |
| https://virtina.com/b2b-ecommerce-development/ | Yes | page 30546; CTA and cluster hub |
| https://virtina.com/woocommerce-punchout-catalog-integration/ | Yes | Punchout row |
| https://virtina.com/ecommerce-cart-migration/ | Yes | Migration CTA |
| https://virtina.com/get-in-touch/ | Yes | Contact CTA |

Links NOT to use: shopify.com, bigcommerce.com and any other competitor-platform domain (MUST-FOLLOW section 6). Two external links maximum. Suggested external: docs.bigcommerce.com is a BigCommerce domain, so the competitor rule applies; the two permitted externals should be neutral sources, or the post should carry no external vendor link and cite the vendor pages as plain text with a date. Analyzer to decide.

## 6. Semantic terms to cover in the post (10-15, natural use)
company account, buyer hierarchy, company location, catalog, price list, customer group, negotiated price, request for quote, draft order, net terms, purchase order, deposit, quantity rules, volume pricing, quick order list, punchout, ERP sync, webhook, sales rep, masquerade, approval workflow.

## 7. Gap and recommended angle
- Existing coverage is platform-by-platform (40578 Shopify only, 39962 BigCommerce only) or four-platform and shallow (29137, 42692, 43728).
- Unclaimed: a row-by-row B2B head-to-head built from vendor documentation with a stated read date, a verdict by buyer type, and the news hook that Shopify B2B moved to all plans on April 2, 2026.
- Suggested verdict structure (inference, analyzer to confirm): Shopify when buyers are single companies with a few locations, catalogs fit within three market assignments (or Plus), and quoting is off-platform. BigCommerce B2B Edition when buyers are multi-level organizations, quoting and invoicing are core, and an ERP drives pricing. Add: if BigCommerce plan gating cannot be confirmed, say so and tell the reader to confirm it with BigCommerce.
- Format D (decision tree) with Template N comparison table, per the trend brief.

## 8. Stats discipline for the draft
- Do NOT use the Shopify news post's merchant claims (4.1x reorder frequency, 33% self-serve orders, 20% reorder frequency, Snyder results). They are vendor marketing claims and individual merchant examples. They share one source.
- Do NOT use the $36 trillion B2B market figure from the news post.
- Do not print any BigCommerce price or plan-tier fact until a human reads the pricing page.
- Do not print "up to 10 price breaks", "Scripts ended 28 August 2025" or any 43753 or 43728 figure without a vendor read.
