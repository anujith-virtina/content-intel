---
title: "Research: showing LTL freight rates at checkout on a B2B store"
client: virtina
date: 2026-11-26
topic: LTL freight rates at checkout for B2B stores (WooCommerce, Shopify, BigCommerce, Adobe Commerce)
audience: B2B ecommerce managers at manufacturers, distributors and wholesalers who ship pallets or heavy items
stage: research
slug: ltl-freight-rates-heavy-orders
---

# Research notes: LTL freight rates at checkout (Virtina, 2026-11-26)

Checked as of 2026-11-26. Applies the master manual v1.1 (evidence first, no invented facts). No ChatSKU mention anywhere. No competitor-agency comparison.

## 0. Pre-checks run (reported for the analyzer)

Read in order: master manual, MUST-FOLLOW-RULES.md (all sections), published-posts-inventory.md (first 497 of 1,386 lines only; it is stale, last_updated 2026-09-09), addendum 2026-09-10, topic-coverage-map.md (2026-05-07), trend-topics-2026-11-09.md, trends-scan-2026-11-12.md, style/brand.md, audience.md, voice.md. I did not re-read `blog-standard-seo-aeo-geo-aio.md` or the addendum 2026-09-09 in full. The master manual wins over it where they differ.

Live corpus sweep (public REST, 2026-11-26): newest 100 posts listed (newest is 44254, 2026-11-20); posts, pages and search routes queried for `freight`, `LTL`, `NMFC`, `EDI`, `shipping`, `shipping rates at checkout`, `magento development services`, `ecommerce integration services`.

## 1. Chosen topic and why

**Topic:** How a B2B store shows real LTL freight rates (pallet and heavy-item shipping) at checkout, which platform route fits which store, and why quotes drift from carrier invoices.

**Working title (H1):** How do you show LTL freight rates at checkout on a B2B store?
**Alternate H1:** LTL freight at checkout: what WooCommerce, Shopify, BigCommerce and Adobe Commerce can and cannot do
**Proposed slug:** `ltl-freight-rates-heavy-orders` (the natural slug `ltl-freight-rates-checkout` is avoided: CHECK 2 trips on `b2b-ecommerce-checkout-best-practices` only if "b2b" is added; keep `b2b` and `checkout` out. Analyzer to re-run CHECK 2.)
**Search intent:** informational + troubleshooting + decision. Stage: mid-funnel, B2B ecommerce manager scoping a build or fixing a "call for a quote" checkout.
**Fit:** B2B eCommerce for manufacturers and distributors (brand theme 1), platform selection for the actual use case (theme 5), integrations. Not a pure marketing topic. Answerable from public evidence (vendor docs, carrier and industry bodies), as shown below.

### Why this topic
- **Real buyer pain, a shipping-at-checkout gap that sits between Virtina's owned themes.** Heavy and pallet goods cannot ship parcel, so many B2B stores fall back to "call for a quote" or a comment box. Evidence the pattern exists: a BigCommerce agency post describes a Freight option plus a comments box where the buyer names their own freight company or asks for a quote (intuitsolutions.net, see register C12).
- **A real 2025 to 2026 change nobody in the SERP mentions.** NMFTA moved about 2,000 commodity items to density-based classes on 2025-07-19, with more dockets since (register C6, C7). Store catalogs that stored a freight class once may now be wrong. None of 4 competitor pages fetched mention it (section 5).
- **A documented 2026 platform failure mode.** Shopify terminated third-party rate requests early from 2026-02-24 to 2026-03-12, causing no rates or backup rates at checkout, with some LTL carriers among the most affected (C14). Shopify's API doc sets timeouts and "no retry" (C13). That is a diagnostic hook few pages cover.
- **Demand signal: WEAK and unquantified. Be honest in the brief.** I could not run Google Trends (no shell for this agent; the existing scans contain no shipping or freight seed). What I can show: a wide vendor ecosystem selling exactly this on every platform (Eniture, ShipperHQ and others; C8, C9, C10, C11), which implies a real market but is not a volume figure. WordPress.org installs for the two Woo LTL plugins opened are tiny (20+ and 80+ and under 10), so do not call these tools popular. Recommend the orchestrator add seeds `ltl freight shipping ecommerce`, `woocommerce ltl freight`, `freight shipping rates checkout` to trends-seeds.json and re-scan if a volume check is wanted before drafting.

### Gap evidence (corpus, body level)
Zero posts or pages on virtina.com cover LTL rating at checkout. Evidence:
- REST `posts?search=NMFC` returned an empty array. `search=freight`, `search=LTL` returned only passing hits.
- Pages search for `freight` returned only 31209 (B2B agency page); `shipping` pages search returned no freight page.
- Fetched H2/H3 of the closest posts and pages and checked each for LTL, freight class, NMFC, liftgate, carrier-calculated B2B quotes:

| Closest existing property | What it covers | Why this topic differs |
|---|---|---|
| 36560 `how-to-configure-magento-2-shipping-methods` (post) | Magento flat rate, free, table rate, UPS/FedEx/USPS/DHL setup | Parcel only, table rates are merchant-set, no LTL, no freight class, no NMFC. This topic is carrier-calculated pallet freight on 4 platforms. |
| 37009 `magento-shipping-methods` (post, 2024) | Same as above, parcel carriers | Same. |
| 42393 `woocommerce-b2b-pricing-and-access-setup` (post) | Pricing rules, MOQ, RFQ. Mentions freight twice: RFQ when freight cannot be calculated, order-level MOQ for freight-efficient thresholds | It treats freight as a reason for RFQ, never explains how to calculate it. Link to it, do not repeat. |
| 32043 `b2b-ecommerce-checkout-best-practices` (post) | 23 generic checkout tips; "Flexible Shipping Options" is general (expedited, international) | No freight, LTL, class, or rate quoting. |
| 44143 `woocommerce-checkout-not-working-fix` (post, Nov 2026) | Section "Are shipping or tax settings blocking the order?" is about shipping zones and methods | No freight or LTL. Different problem (no methods at all vs freight pricing). |
| 37686 `order-fulfillment-services-ecommerce` (page) | 3PL and warehouse integration, orders out, tracking back, "Custom Middleware and EDI" | No LTL rating, no freight class, no checkout rates. Service page, link target. |
| 43421 `b2b-ecommerce-development-guide-manufacturers` (post) | 20+ H2s, quotes, ERP, payments | No freight or shipping rates sentence. |
| 44225 `ecommerce-erp-integration-netsuite-sap` (post) | ERP data sync | Shipping only in passing (split shipments test). |
| 43907 `shopify-or-bigcommerce-for-wholesale` (post) | 11-row B2B feature table; never mentions freight or LTL | Different question. Do not reuse its table rows (8-gram rule). |
| 15147 `ecommerce-experience-for-b2b-company` (old post) | One passing mention of "warehouse pickup and LTL freight" | Passing mention only. |

- Residual check for the analyzer: REST search for `LTL` also returned 10635 and 28718, which I did not open. They are a 2025 B2B trends post and the WooCommerce complete guide, so a passing mention is likely. Open both before locking the brief.
- Not a repeat of recent posts. Avoided angles: Elogic vs Virtina, outgrow platform, NetSuite/SAP/Dynamics integration, SaaS platforms 2026, Codeable, IWD, BigCommerce vs Shopify B2B, WP security, checkout refresh, Magento to Woo, backorders, order emails, quick order form, B2B marketplaces.
- Pages: no page owns the keyword. 36749 title mismatch rule: I matched on slug and H1, not title, for 37686.

### Uniqueness checks (preliminary, analyzer must finalize the audit file)
- CHECK 1 title: no existing title shares 3 consecutive content words with "show LTL freight rates at checkout". PASS.
- CHECK 2 slug: `ltl-freight-rates-heavy-orders` shares no word with any slug in the 100 newest or the inventory headings I read. PASS (provisional).
- CHECK 3 primary keyword "LTL freight shipping at checkout": not claimed. PASS.
- CHECK 4 angle: no existing post argues this. PASS.
- CHECK 5 cluster: shipping and checkout properties on site are about 4 (36560, 37009, 32043, 37686 as page) and none on LTL. Under the threshold of 5 for this sub-niche. PASS, note borderline on the general "shipping/checkout" cluster. A `uniqueness-audit-2026-11-26.md` file still has to be written (not done by me; I only did research).

## 2. Question variants (LLM-style)

1. How do I show LTL freight rates at checkout on my B2B website?
2. Can WooCommerce show live freight quotes for pallet orders?
3. Does Shopify support LTL freight rates at checkout, and on which plans?
4. Does BigCommerce calculate LTL freight shipping rates?
5. Does Adobe Commerce (Magento) have built-in LTL freight shipping?
6. What product data do I need before a store can quote freight (weight, dimensions, freight class)?
7. Why does my store show the wrong freight cost at checkout, or a different cost than the carrier invoice?
8. Why does my checkout show a flat "backup" shipping rate instead of the live LTL rate?
9. When should a B2B order switch from parcel to LTL freight?
10. How do I add liftgate, residential or inside delivery fees to a checkout freight quote?
11. Do I need to update my freight classes after the NMFC changes?
12. Should a B2B store use live freight rates or a "request a quote" form for heavy items?

## 3. Direct answer (about 100 words, draft for the brief)

To show LTL freight rates at checkout, your store needs three things: complete product data (weight, dimensions, a current freight class), a connection to your carrier or broker accounts, and rules that decide when a cart ships freight instead of parcel. WooCommerce, Shopify, BigCommerce and Adobe Commerce do not rate LTL freight on their own, so each relies on a shipping app, plugin or extension. Plan limits differ: Shopify needs carrier-calculated shipping enabled. Accuracy depends on classes and accessorials like liftgate. If any input is missing or a carrier times out, many stores show a backup rate or block checkout.

(Word count about 105. Every sentence is supported in the register: C1, C2, C4, C5, C8, C9, C13, C15.)

## 4. Claim-to-source register

All URLs below were opened (fetched successfully) in this run on 2026-11-26 unless the status says otherwise. "Vendor" = vendor-authored claim, never present as independent.

| # | Claim (paraphrased) | Source URL | Source date / checked | Confidence | Caveat |
|---|---|---|---|---|---|
| C1 | WooCommerce shipping classes group products and do not create rates on their own. Class-specific costs are added to methods like flat rate. The page does not cover carrier-calculated freight or freight class. | https://woocommerce.com/document/product-shipping-classes/ | checked 2026-11-26 | High | Official doc, no date seen. Says nothing about LTL, so "core Woo does not rate LTL" is an inference from silence. Safe wording: "Woo's shipping class doc covers flat-style costs only". |
| C2 | WooCommerce Shipping extension labels: legacy extension covers USPS and DHL Express, newer one adds UPS and FedEx. No LTL mentioned. | https://woocommerce.com/document/woocommerce-shipping-and-tax/ | 2026-11-26 | Medium | Concerns labels, not checkout rates. Use only as "no LTL carrier listed". |
| C3 | R+L Carriers LTL plugin (Eniture, v3.3.21): needs R+L account and API key, Eniture API key. Per product: weight, dimensions, freight class from NMFC directory. If no class, it estimates from density. Supports liftgate, residential, limited access, backup rates, markup. Needs paid API key after a free trial. If any cart item is tagged LTL, whole cart ships LTL. Invoices can differ from quotes if shipment details or add-ons differ. | https://wordpress.org/plugins/ltl-freight-quotes-rl-edition/ | listing viewed 2026-11-26 ("updated 1 month ago") | High for what the listing says | Vendor listing. 20+ active installs. Listing says "tested up to WordPress 7.1.5" as shown, so recheck current version numbers before citing. Price tiers not given. |
| C4 | A second Woo plugin for R+L only (v3.0.0, other author): needs MyRLC B2B API key, weight, dimensions, valid NMFC class; liftgate and inside delivery add-ons; minimum freight weight; quotes R+L only; Canada-to-Canada unsupported; no fallback rate mentioned. | https://wordpress.org/plugins/woo-shipping-method-rl-carriers/ | last modified Nov 3 2026 per page | Medium | 80+ installs, no reviews, 0 of 2 support issues resolved. Illustrates "one carrier per plugin" pattern. Do not recommend by name. |
| C5 | A freight broker plugin (Freight and Logistics, Inc.) shows up to 4 delivery levels, works with block and classic checkout and HPOS, and if a freight price is unavailable the shopper cannot finish checkout for that cart. Uses its own product spreadsheet, not Woo's fields. Sends cart and order data to an external server. | https://wordpress.org/plugins/fl-checkout-rates/ | page header Nov 12 2026 | High for listing | Fewer than 10 installs. Use only to show the "block checkout" vs "fallback rate" design choice. Do not recommend. |
| C6 | NMFC Docket 2025-1 took effect 2025-07-19: about 2,000 commodity items moved to density-based classes, a 13-tier density scale replaced 11 tiers, adding classes 50 and 55. | https://www.odfl.com/us/en/resources/freight-knowledge/odfl-blog/nmfc-class-changes | page viewed 2026-11-26 | Medium-high | Source is a carrier (Old Dominion Freight Line), not NMFTA. NMFTA page (C7) is general and did not state the date or the scale. Say "according to carrier ODFL's summary". |
| C7 | NMFTA says ClassIT+ is the official digital NMFC. It advises shippers to review common commodities, update TMS, quoting and rating tools, coordinate with carriers, and record exact dimensions on every bill of lading. Access needs a subscription. | https://info.nmfta.org/2025-nmfc-changes | viewed 2026-11-26 | High | Official body. The page gave no dates or class details. The old NMFC Item Lookup is described elsewhere as unsupported (search summary, not verified on NMFTA). Do not claim that. |
| C8 | Later dockets (carrier summary): 2025-2 on 2025-12-06, 2026-1 on 2026-05-23, 2026-2 scheduled 2026-12-12 (glassware, building woodwork, crate and reel rules), 2026-3 proposed for 2027-01-23 and touching Item 640 (mixed-commodity rule), released 2026-11-06. | https://www.odfl.com/us/en/resources/freight-knowledge/odfl-blog/nmfc-class-changes | viewed 2026-11-26 | Medium | Single carrier source. Future items are "scheduled" or "proposed". State "as of 2026-11-26, per ODFL". Recheck before publish. |
| C9 | Density formula as given by ODFL: density is weight divided by cubic feet, cubic feet is L x W x H in inches divided by 1,728. Page lists classes from 400 (under 1 lb/cu ft) to 50 (over 50 lb/cu ft). | same ODFL URL | 2026-11-26 | High (standard arithmetic) | Do not publish a full density-to-class table. Class depends on item rules. Point readers to ClassIT+. |
| C10 | Shopify: third-party carrier-calculated shipping is available on Advanced and Plus. Grow stores can add it for an extra monthly fee or on annual billing. | https://help.shopify.com/en/manual/shipping/setting-up-and-managing-your-shipping/enabling-shipping-carriers | no page date; viewed 2026-11-26 | High | Shopify page (competitor domain, do NOT link). Name no dollar fee. The Grow wording can change; recheck on drafting day. |
| C11 | Shopify carrier service API: rate-response timeout 10 s under 1,500 RPM, 5 s at 1,500 to 3,000, 3 s above 3,000. No retry. Timeouts and errors trigger backup rates. Successful responses cached 15 min, errors 30 s. Store must be Advanced or higher, or yearly billing, or have the feature added. | https://shopify.dev/docs/api/admin-rest/latest/resources/carrierservice | viewed 2026-11-26 | High | Shopify says it may change these. Competitor domain, do not link. The page is REST "latest"; check if flagged legacy. |
| C12 | Shopify backup rates are fallback prices shown when app or carrier rates fail or load too slowly. Advice: add flat rates and make sure products have weights, since a product with no weight counts as 0. | https://help.shopify.com/en/manual/shipping/setting-up-and-managing-your-shipping/backup-rates | 2026-11-26 | High | Do not link. |
| C13 | ShipperHQ incident: Shopify cut rate requests early from 2026-02-24 to 2026-03-12, giving no rates or backup rates. Affected all third-party rate providers; slowest carriers (FedEx small package with dates, some LTL) hit hardest. Fix about 4 AM CT on 2026-03-12. | https://docs.shipperhq.com/march-2026-incident-shopify-terminating-rate-request-early-triggering-backup-rates | viewed 2026-11-26 | Medium-high | Vendor incident report, root cause stated by the vendor as Shopify-side. Attribute to ShipperHQ. Avoid blaming Shopify as fact. |
| C14 | ShipperHQ doc: BigCommerce and Shopify do not natively support accessorial options (liftgate, inside delivery) in checkout. Workaround: duplicate the LTL carrier per accessorial, clunky. Doc dated 2025-12-01. | https://docs.shipperhq.com/how-to-support-freight-accessorials-on-bigcommerce-and-shopify | 2025-12-01 | Medium | Vendor doc, may be out of date. A merchant on a different tool may do it differently. Say "per ShipperHQ's documentation". |
| C15 | ShipperHQ doc (dated 2026-09-14): freight class set per item (Magento 2 only), by shipping group, or per box; carrier default class used otherwise; mixed classes in one shipment, highest class rates every package; LTL triggers by minimum weight threshold (example 150 lb) or by freight-only product or group; when LTL triggers other carriers are hidden by default; LTL needs ShipperHQ Standard plan or above. | https://docs.shipperhq.com/ltl-freight-carrier-configuration | 2026-09-14 | Medium-high | One vendor's behavior, not platform behavior. Frame as "how one rating tool does it". The "150 lb" is an example in their doc, not a rule. |
| C16 | ShipperHQ marketing: 30+ and 36+ carriers (page contradicts itself), automatic palletization, liftgate, residential, inside delivery, limited access, white glove, 15-day trial, no pricing shown. Supports Shopify, BigCommerce, Adobe Commerce, Magento, WooCommerce. | https://shipperhq.com/ltl-freight-shipping-rates | 2026-11-26 | Low-medium | Vendor marketing, internally inconsistent. Use only for "tools of this kind support these accessorials". No counts. |
| C17 | Adobe Commerce integrates out of the box with UPS, USPS, FedEx and DHL. No LTL carrier is listed. | https://experienceleague.adobe.com/en/docs/commerce-admin/stores-sales/delivery/shipping-carriers/carriers | 2026-11-26 | High | Official doc. "Not listed" is not "impossible": extensions exist (C15). |
| C18 | BigCommerce shipping provider mechanism: BigCommerce checks its cache first, then sends items, origin, destination to the provider's Quote URL, lists quotes lowest to highest. One registered carrier per app. The doc states no timeout, fallback or plan restriction. | https://docs.bigcommerce.com/developer/docs/integrations/shipping-providers | 2026-11-26 | High for what it says | Competitor domain, do NOT link. Do NOT claim BigCommerce has or lacks a fallback or timeout; the doc is silent. |
| C19 | Eniture BigCommerce guidance (via search summary): an incorrectly set freight class can cause unexpected charges and fees. | https://eniture.com/bigcommerce-real-time-shipping-quotes/ | NOT OPENED (page fetch returned only the title) | Low | Do not use. Listed so nobody re-adds it as verified. |
| C20 | FedEx Ground takes parcels up to 150 lb, 108 in long, 165 in length plus girth. | https://www.easypost.com/fedex-package-restrictions | 2026-11-26 | Medium | Secondary source (EasyPost). FedEx.com and UPS.com returned access denied to me, so the carrier-primary check failed. Analyzer: have a human open FedEx or UPS size and weight pages, or attribute the figure to EasyPost and state that carriers set their own limits. |
| C21 | A BigCommerce agency post describes a "Freight" option for orders over 150 lb where UPS no longer applies, plus a checkout comments box for the buyer's own freight company, or blank to request a quote. | https://www.intuitsolutions.net/blog/bigcommerce-shipping-customization/ | 2026-11-26 | Medium | Single agency's example, about 250 to 300 words, undated. Use as "one documented pattern", not as industry practice. |
| C22 | Virtina's own existing posts (see section 1 table): none cover LTL or freight class. | virtina.com URLs in the table | opened 2026-11-26 | High | Internal fact, backed by fetched headings. |

**Cross-source conflicts:** ShipperHQ says 30+ carriers in some sections and 36+ in others (C16). The ODFL summary says 2,000 items moved; NMFTA's page did not state a number (C6, C7). A search summary said liftgate fees "$75 to $150" from a vendor page; I did not open that page, so it is not in the register.

## 5. DO-NOT-CLAIM list

- Any freight price, liftgate fee, or accessorial dollar figure (no primary source; the "$75 to $150" and "28 percent rise" numbers were vendor-marketing or unsourced).
- "66 percent of shoppers expect free shipping" (unsourced on the vendor page).
- Any abandonment or conversion statistic tied to shipping cost, any "% of B2B buyers want freight at checkout" figure. Baymard's real figures are B2C and the "48 percent" figure is banned.
- Any claim that BigCommerce has or lacks a timeout, a fallback rate, or a plan limit for real-time quotes (doc silent).
- Shopify plan prices or the exact fee to add carrier-calculated shipping.
- UPS limits (UPS site blocked me). FedEx 150 lb only as "per EasyPost".
- Any statement that NMFTA made a class change that was not on a page I opened (NMFTA's own page gave no dates or class specifics).
- "The NMFC change broke your store." Only: "stored classes may be out of date, check them".
- Carrier or broker names as recommendations. Plugin names only as illustration of the data they require, never as picks. No "best LTL plugin".
- Any Virtina client case, result, revenue or conversion outcome. There is no approved first-party freight case. Worked examples must be labelled "hypothetical".
- That any platform "cannot" do something without "natively" and the source and date.
- That Eniture, ShipperHQ or another tool is "the standard".
- "AI will cite this" or any ranking promise.
- Do not link shopify.com, bigcommerce.com or other platform/competitor domains. Max 2 external links total.

## 6. Competitor scan (SERP: "how to show LTL freight rates at checkout")

The searches returned vendor pages, not editorial articles. No independent guide ranked in either query. I fetched 4. (Per section 4c, the full competitor-analysis file `competitor-analysis-2026-11-26.md` still needs to be written; the facts are here. I could not see SERP positions or traffic, only result order from my search tool, which is not a rank report.)

| # | URL | Owner | About words | What it covers | What it misses |
|---|---|---|---|---|---|
| 1 | https://shipperhq.com/solutions/bulky-goods | ShipperHQ (vendor) | about 1,400 | Per-item rates, 30+ LTL carriers, accessorials, palletizing, rules by weight or zone, testimonials | Unsourced stats (28 percent, 66 percent), no NMFC change, no backup-rate behavior, no decision between LTL and parcel beyond a 150 lb example, no quote-vs-invoice validation |
| 2 | https://shippeek.com/use-cases/ecommerce-ltl-shipping/ | ShipPeek (vendor) | about 600 to 700 body | Live rates from 100+ carriers, WooCommerce plugin, demo | No sources for "under 2 seconds", no NMFC, no backup rates, no plan or decision guidance |
| 3 | https://www.kuehne-nagel.com/ca/how-to/e-commerce/ltl-shipping-e-commerce-solutions | Kuehne+Nagel (3PL) | about 500 | Why transparent freight rates help buyers, free-shipping threshold idea | No platforms, no class or NMFC, no fallback, no accessorial detail beyond liftgate |
| 4 | https://www.intuitsolutions.net/blog/bigcommerce-shipping-customization/ | Intuit Solutions (BigCommerce agency) | about 250 to 300 | A Freight option for over 150 lb plus a quote comment box | One platform, no freight class, no accessorials, no technical detail |

Also appearing but not fetched: Eniture and Shopify app listings, Shopify's own LTL blog post, Folio3 solution page, FreightGate listing.

**The gap:** nobody gives a platform-neutral decision guide (which route fits which store), none covers the NMFC density change for catalog data, none explains backup-rate and timeout failure (the Shopify 2026 incident), none validates quotes against invoices, and none covers when "request a quote" is the right answer. Vendors have no incentive to say when not to use live rates.

## 7. Proposed question-led outline (Format A diagnostic with a decision table, or Format B Q&A; analyzer to choose and apply the rotation rule, since recent posts leaned on Format D)

H1: How do you show LTL freight rates at checkout on a B2B store?

Answer-first intro (about 100 words, no repeat of the direct answer in key takeaways).

1. **When should an order ship LTL instead of parcel?** Rule-based triggers: minimum cart weight, freight-only products, pallet quantities, carrier parcel limits (FedEx Ground per EasyPost, C20). Note each carrier sets its own limits. Short H3s: "Which products always ship freight", "What happens in mixed carts" (C3: one LTL item sends whole cart LTL on one plugin; C15: other carriers hidden by default on one tool).
2. **What product data does a store need before it can quote freight?** Weight, dimensions, freight class, handling units. Density formula (C9). Missing data is the top cause of wrong quotes (C3 density estimate, C12 product with no weight counts as 0). Include a data-readiness checklist.
3. **What changed in freight classes, and does your catalog need a recheck?** NMFC 2025-1 and later dockets (C6, C7, C8). Check against ClassIT+. Hypothetical example, labelled, of a stale class producing a quote that differs from the invoice.
4. **What can each platform do natively, and what needs an app?** Comparison table with the same criteria for all four: native LTL carrier, route to live LTL, plan gating, accessorials, timeout and fallback behavior, who owns product class data. Dated "as of 2026-11-26", scoped to US LTL, stating "not documented" where docs are silent (BigCommerce timeout and fallback, C18). Sources C1, C2, C10, C11, C17, C18, C14.
   - H3 WooCommerce, H3 Shopify (plan and timeout, C10, C11), H3 BigCommerce, H3 Adobe Commerce.
5. **How do liftgate, residential and inside delivery fees get into the quote?** Accessorial handling and the platform limitation (C14, C16). Buyer-facing wording at checkout.
6. **Why does checkout show a backup rate or the wrong freight cost?** Diagnostic: symptom, likely cause, how to test, when to escalate. Causes with sources: timeouts and no retry (C11), the Feb to Mar 2026 incident (C13), missing weight (C12), missing or stale class (C3), incomplete address, mixed origins (C5). Plugin design choice: fallback rate vs block checkout (C3 backup rates; C5 blocks).
7. **Should you show live rates or ask for a quote?** Decision criteria, not "it depends": live rates when data is clean, catalog is stable and carriers are supported; quote request when freight is custom, crated, multi-stop, or class data is unreliable. Link to RFQ guidance on 42393.
8. **How do you test and monitor freight quotes?** Test plan (5 to 10 real orders against carrier-rated shipments, compare after delivery, review reweigh notes), backup-rate monitoring (C12, C13), a recheck after docket changes, ERP as source of truth for weights and classes (link to 44225).
9. **When should you bring in a developer?** Escalation: multi-warehouse routing, ERP-owned weights, custom pallet logic, 3PL. Contextual links to service pages.
10. **People also ask** (3) and **FAQ**: extra questions only, not repeating the answers above. Candidates: Can I mix parcel and LTL in one order? Can I mark up freight rates? Does free shipping apply to LTL? (no source yet, would need sourcing or be dropped) Do I need NMFC numbers or only classes?

Required elements (MUST-FOLLOW 4b): problem/solution article, so a case or example snippet is required. There is no verified Virtina freight case. Use one clearly labelled **hypothetical** worked example (distributor, 2 products, one class correction) and say so, or ask the user for an approved real project. Comparison table (Template N). Checklist (data readiness). FAQ 6 to 8 is a Virtina house rule (MUST-FOLLOW 4b table), but the master manual says no forced FAQ counts: the master wins, so analyzer should flag that conflict to the user and use what the questions justify.

Semantic terms to weave in naturally (10 to 15): LTL, less-than-truckload, freight class, NMFC, density, pallet, handling unit, accessorial, liftgate, residential delivery, limited access, bill of lading, carrier-calculated shipping, negotiated rates, backup rate, minimum weight threshold, ship-from location, 3PL, TMS, dimensional weight, request-for-quote.

Voice and format reminders for the creator: sentences 20 words or fewer, paragraphs 3 sentences or fewer, first sentence of each H2 answers it, 6+ H3s, sentence-case headings, no em dashes, no promotional "our" interlinks, anchors are 2 to 5 word noun phrases, 5 to 10 internal links in body only, 2 external links max, no competitor domains.

## 8. Internal link candidates (all returned `status: publish` from virtina.com REST or opened as pages, 2026-11-26)

Redirect-not-followed 200 checks were NOT run by me (WebFetch follows same-host redirects). The publisher must run the section 6 check before any PUT. Several URLs came from the REST `link` field, which is the canonical.

| Anchor idea (2 to 5 words) | URL | Purpose |
|---|---|---|
| quote request workflow | https://virtina.com/woocommerce-b2b-pricing-and-access-setup/ | Section 7: when RFQ beats live freight |
| ERP integration guide | https://virtina.com/ecommerce-erp-integration-netsuite-sap/ | Section 8: ERP owns weights and classes |
| B2B platform comparison | https://virtina.com/shopify-or-bigcommerce-for-wholesale/ | Section 4: Shopify vs BigCommerce B2B context (no table reuse) |
| 3PL integration | https://virtina.com/order-fulfillment-services-ecommerce/ | Section 9: multi-warehouse, 3PL (service page) |
| WooCommerce development partner | https://virtina.com/platforms/woocommerce-development-services/ | Money page, WooCommerce route |
| B2B eCommerce development | https://virtina.com/b2b-ecommerce-development/ | Money page, B2B build |
| Magento development services | https://virtina.com/platforms/magento-development-services/ | Adobe Commerce route (page id 302) |
| Shopify development services | https://virtina.com/platforms/shopify-development-services/ | Shopify route (page id 10158; a second page 41866 `/shopify-development-services/` also exists) |
| BigCommerce development services | https://virtina.com/platforms/bigcommerce-development-services/ | BigCommerce route (page id 10168 from the earlier 2026-11-09 sweep and search; not re-fetched today) |
| missing shipping options | https://virtina.com/woocommerce-checkout-not-working-fix/ | Section 6, when no methods appear at all |
| manufacturer B2B build | https://virtina.com/b2b-ecommerce-development-guide-manufacturers/ | Context for manufacturers |
| Magento shipping setup | https://virtina.com/how-to-configure-magento-2-shipping-methods/ | Only to say parcel carriers are covered there; links to avoid duplicating |
| contact page | https://virtina.com/get-in-touch/ | Conclusion CTA only (the internal-links-in-body rule means the CTA sits in a separate block; analyzer to decide) |

Known dead path, never use: `/contact/`, `/woocommerce-development-services/` (use the `/platforms/` form).

## 9. Evidence still needed or open for the analyzer and human

1. Approved first-party evidence: any real Virtina freight-rate project? None found. Ask the user. If none, the example stays "hypothetical".
2. A carrier-primary source for the parcel-to-freight threshold (UPS and FedEx pages were access denied to me). Alternatively drop the numeric limit and say "carriers set their own parcel limits".
3. NMFTA docket page (primary) for dates. NMFTA's pages I opened lacked them. If the human cannot open them, attribute dates to ODFL.
4. Recheck Shopify plan wording and BigCommerce docs on the drafting day.
5. Open the two residual LTL search hits (10635, 28718).
6. Optional demand check via Google Trends for the seeds above.
7. Write `uniqueness-audit-2026-11-26.md` and `competitor-analysis-2026-11-26.md` per MUST-FOLLOW sections 1 and 4c (not created by this research pass).
8. Confirm whether to link no platform vendor domains at all (rules say yes) and which 2 external links, if any: candidates are NMFTA (https://info.nmfta.org/2025-nmfc-changes) and Adobe Experience League (C17). Neither is a competitor domain.

## 10. Gate status (master manual section 17, research stage)

- Gate 1 and 2: register built; every URL opened except C19 (flagged unused).
- Gate 3: internal links confirmed to exist via REST; redirect check pending at publish.
- Gate 4: no case study exists; hypothetical only.
- Gate 7: comparison criteria defined, dated 2026-11-26, "not documented" used where docs are silent.
- Gate 8 and 10: technical statements are version-aware; brand claims limited.
- Status: NOT READY FOR PUBLICATION is not yet applicable (no draft). Blockers to clear before publishing: items 1, 2, 3 and 7 in section 9.
