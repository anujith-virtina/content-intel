---
title: "How do you show LTL freight rates at checkout on a B2B store?"
client: virtina
date: 2026-11-26
topic: Showing LTL (pallet and heavy-item) freight rates at checkout on a B2B store, by platform, with data readiness and failure diagnosis
audience: B2B ecommerce managers at manufacturers, distributors and wholesalers who ship pallets or heavy items (US domestic LTL)
stage: draft
slug: ltl-freight-rates-heavy-orders
format: B
brief: clients/virtina/output/briefs/ltl-freight-rates-heavy-orders-2026-11-26.md
author: Gigi JK
word_count: 2750
headlines:
  - "How do you show LTL freight rates at checkout on a B2B store?"
  - "LTL freight at checkout: how each platform gets rates to the cart"
  - "Why your B2B checkout shows the wrong freight cost, and what to fix first"
---


[FEATURED IMAGE]

[SUMMARY]

Live LTL rates at checkout need clean product data, a rating app tied to your carrier accounts, and trigger rules. Per docs checked on 2026-11-26, WooCommerce, Shopify, Adobe Commerce and BigCommerce each reach live LTL rates through a third-party tool.

Accuracy then depends on current freight classes, accessorials such as liftgate, and how the app handles a slow carrier. If your data is not ready, a quote request is the safer checkout.

[INTRODUCTION]

Heavy pallet goods often cannot ride parcel service. So many B2B stores fall back to a "call for a quote" line or a comment box at checkout. One BigCommerce agency documents this pattern.

This post helps you decide three things. Should you show live rates or ask for a quote? Which route fits your platform, and what should you fix first?

LTL means less-than-truckload: palletized freight that shares trailer space with other shippers. The scope is US domestic LTL. Platform and plan facts were checked on November 26, 2026, and the post gives no prices and recommends no carriers.

[TOC]

[H2: When should an order ship LTL instead of parcel?]

An order should ship LTL when your rules say it is too heavy or too bulky for parcel service. Each parcel carrier sets its own size and weight limits. Your store sets the trigger that sends a cart to freight.

Three trigger types are common: a minimum cart weight, freight-only products, and pallet quantities. One rating tool documents the first two (vendor documentation dated 2026-09-14). A pallet rule is one you define in your own store logic.

[H3: Which products always ship as freight?]

Some products are too large for parcel service even alone. You can flag a product, or a product group, as freight-only. One rating tool documents that option and triggers LTL whenever a flagged item is in the cart.

Flag these products once, at the product or group level. Then no cart can slip through at a parcel rate by accident.

[H3: What happens when a cart mixes parcel and freight items?]

Behavior differs by tool, so test it. One carrier-specific WooCommerce plugin listing says a single LTL-tagged item sends the whole cart LTL. One rating tool hides other carriers by default once LTL triggers.

Both describe one tool each, not a platform rule. Decide in advance whether you want that behavior, then confirm it in a test cart.

**Decision rule:** If any product cannot ride parcel, define its trigger before you choose an app.

[H2: What product data does a store need before it can quote freight?]

A store needs weight, dimensions and a freight class for every product it may ship by freight. Two WooCommerce plugin listings on WordPress.org, checked on 2026-11-26, require all three fields. This post names neither plugin.

[H3: How is freight density calculated?]

Density is weight divided by cubic feet. Cubic feet is length times width times height, in inches, divided by 1,728. That is the formula the carrier ODFL publishes.

Density is only part of the class decision, because item rules also apply. So this post prints no density-to-class table.

[H3: What happens when the data is missing?]

Missing data tends to produce a wrong quote, not an error message. One WooCommerce plugin listing says it estimates a class from density when none is set. Shopify's backup rates help page says a product with no weight counts as zero.

Both statements were checked on 2026-11-26. In both cases checkout can still show a price, and the price rests on a guess.

[H3: Where should the data live?]

Virtina's view: one system should own weights, dimensions and classes. That is usually the ERP or a product information system, which pushes the values to the store. Two copies of the same number drift apart.

An [INTERNAL LINK: ERP integration guide | purpose: /ecommerce-erp-integration-netsuite-sap/] explains how that sync is planned. Plan it before you connect a rating app.

**Decision rule:** If you cannot say where the class lives, fix that before you quote live.

[BODY IMAGE]

[H2: Did the NMFC changes make your stored freight classes out of date?]

Possibly, because per carrier ODFL's summary about 2,000 commodity items moved to density-based classes on 2025-07-19. That does not mean your store is broken. It means classes set before that date are worth rechecking.

NMFC is the National Motor Freight Classification, the system behind freight classes. Classes keep moving, so a one-time check will age.

[H3: Which dockets matter as of November 26, 2026?]

As of 2026-11-26, [EXTERNAL LINK: ODFL's class change summary | url: https://www.odfl.com/us/en/resources/freight-knowledge/odfl-blog/nmfc-class-changes/ | target=_blank rel="noopener noreferrer"] lists docket 2025-2 on 2025-12-06 and docket 2026-1 on 2026-05-23. The same page shows docket 2026-2 as scheduled for 2026-12-12. It shows docket 2026-3 as proposed for 2027-01-23.

That is one carrier's summary. Confirm the dates with your own carrier, because proposed items can change.

[H3: Hypothetical example: when the catalog and the real pallet disagree]

This is a hypothetical example, not a client project or a real carrier rating. A catalog lists one pallet at 800 lb and 48 x 40 x 36 in. That is 69,120 cubic inches, or 40 cubic feet, so 20 lb per cubic foot.

The pallet as actually built and shipped is 48 in high. That is 92,160 cubic inches, about 53.3 cubic feet, so 15 lb per cubic foot.

ODFL's page lists lower densities in higher class numbers. So a carrier measuring the real pallet may rate it differently from the checkout quote.

The quote did what its data told it to. The data was wrong.

[H3: How do you recheck a class?]

NMFTA, the industry body behind the NMFC, says ClassIT+ is the official digital NMFC, and it needs a subscription. Its [EXTERNAL LINK: ClassIT+ guidance | url: https://info.nmfta.org/nmfc-changes | target=_blank rel="noopener noreferrer"] advises shippers to review common commodities. It also tells them to update quoting and rating tools and coordinate with carriers.

NMFTA also advises recording exact dimensions on every bill of lading. That gives you a record to compare against the quote later.

[H2: What can WooCommerce, Shopify, Adobe Commerce and BigCommerce do natively?]

On the documentation checked on 2026-11-26, all four platforms reach live LTL rates through a third-party app, plugin or extension. The table gives the same four criteria for each platform. Adobe Commerce (Magento) is the platform Adobe documents on its Experience League pages.

[TABLE: Checked 2026-11-26. US LTL scope. Sources named in each cell. "Not documented" means the page checked is silent, not that the feature is missing.]
| Platform | How LTL rates reach checkout | Plan or setup gate | What to verify |
|---|---|---|---|
| Shopify | Third-party app through Shopify's carrier service feature (Shopify developer docs) | Carrier-calculated shipping is on Advanced and Plus. Grow can add it for an extra monthly fee or on annual billing (Shopify Help Center). No fee amount stated. | The app's timeout handling, backup rates, a weight on every product, accessorial support |
| WooCommerce | LTL plugin or rating service. Core shipping classes group products for flat-style costs (WooCommerce docs). The WooCommerce Shipping extension lists no LTL carrier. | Some plugins need a paid API key after a trial (one listing) | Fallback rate or blocked checkout, block and classic checkout support, where product freight data lives |
| Adobe Commerce | Extension or rating service. Out-of-box carriers are UPS, USPS, FedEx and DHL (Adobe Experience League). | Per extension. Version support varies by extension. | That the extension supports your Adobe Commerce version, and where per-item class is stored |
| BigCommerce | Shipping provider app. BigCommerce checks its cache, then sends items, origin and destination to the provider's quote URL. One carrier per app (BigCommerce developer docs). | Not documented on the page checked | Ask the vendor about timeouts and fallback. The page checked states neither |

[H3: How does LTL reach checkout on Shopify?]

On Shopify, a third-party app delivers LTL rates through the carrier service feature. Carrier-calculated shipping is on Advanced and Plus plans. Grow stores can add it for an extra monthly fee or on annual billing (Shopify Help Center, checked 2026-11-26).

Shopify's developer docs set a timeout for each rate request by request volume. It is 10 seconds under 1,500 requests per minute, 5 seconds from 1,500 to 3,000, and 3 seconds above 3,000. Shopify says these values may change.

There is no retry. Timeouts and errors trigger backup rates. Successful responses are cached for 15 minutes, and errors for 30 seconds (Shopify developer docs, checked 2026-11-26).

B2B plan context sits in a [INTERNAL LINK: Shopify or BigCommerce wholesale | purpose: /shopify-or-bigcommerce-for-wholesale/] comparison. Custom rating logic is development work, and [INTERNAL LINK: Shopify development services | purpose: /platforms/shopify-development-services/] cover that.

[H3: How does LTL reach checkout on WooCommerce?]

On WooCommerce, an LTL plugin or a rating service supplies the freight rates. WooCommerce's shipping class doc covers flat-style costs only. The WooCommerce Shipping extension lists UPS, FedEx, USPS and DHL Express, with no LTL carrier (WooCommerce docs, checked 2026-11-26).

The freight plugin listings checked need a carrier account and an API key. Two WordPress.org listings checked quote one carrier each. One freight broker listing uses its own product spreadsheet instead of WooCommerce's product fields.

Custom freight rules are a job for [INTERNAL LINK: WooCommerce development services | purpose: /platforms/woocommerce-development-services/]. Test any plugin on your own catalog first.

[H3: How does LTL reach checkout on Adobe Commerce?]

On Adobe Commerce, LTL rates come from an extension or an outside rating service. Adobe's documentation lists UPS, USPS, FedEx and DHL as the out-of-box carriers. It lists no LTL carrier (Adobe Experience League, checked 2026-11-26).

Not listed does not mean impossible. One rating tool documents a per-item freight class field for Magento 2 only (vendor documentation dated 2026-09-14). Confirm your version is supported before you buy any extension.

Custom carrier work is development work, and [INTERNAL LINK: Magento development services | purpose: /platforms/magento-development-services/] cover it.

[H3: How does LTL reach checkout on BigCommerce?]

On BigCommerce, a shipping provider app supplies the rates. BigCommerce checks its cache first, then sends the items, origin and destination to the provider's quote URL. It lists the quotes from lowest to highest.

Each provider app registers one carrier (BigCommerce developer docs, checked 2026-11-26). The page is silent on timeouts, fallback rates and plan limits. This post makes no claim either way, so ask any vendor you evaluate.

Teams that need a custom provider app often work with [INTERNAL LINK: BigCommerce development services | purpose: /platforms/bigcommerce-development-services/].

[BODY IMAGE]

[H2: How do liftgate, residential and inside delivery fees get into the quote?]

Accessorial fees reach the quote only if your rating tool requests them and checkout captures the buyer's delivery details. A loading dock or a home address decides which options apply. The rating tool then passes those options to the carrier.

One WooCommerce plugin listing supports liftgate, residential and limited-access options. A second listing offers liftgate and inside delivery add-ons. Both were checked on 2026-11-26.

Rating tools of this kind list the same kinds of options on their marketing pages. Ask each vendor for the exact list and how it reaches the carrier request.

[H3: What can the buyer choose at checkout?]

Virtina's view: ask plain questions at checkout.

Does the delivery address have a dock? Is it a residential address or a business? Does the carrier need an appointment?

The app can then pass the right options to the carrier request. The fee amounts come back in the carrier or broker quote, and this post lists none.

[H3: Where do Shopify and BigCommerce fall short on accessorials?]

Per ShipperHQ's documentation, dated 2025-12-01, BigCommerce and Shopify do not natively support accessorial options at checkout. The documented workaround is to duplicate the LTL carrier once per accessorial. ShipperHQ describes that workaround as clunky.

That page may be out of date. Recheck with the rating tool you evaluate, because a different tool may handle it differently.

[H2: Why does checkout show a backup rate or the wrong freight cost?]

Checkout can show a backup rate when the rating tool fails or times out. A wrong cost often traces to missing or outdated product data. The table pairs each symptom with a likely cause and a safe first test.

[H3: What do the common symptoms point to?]

[TABLE: Symptoms, likely causes and first tests. Sources are named in each cell, checked 2026-11-26.]
| Symptom | Likely cause | Safe first test |
|---|---|---|
| Flat or backup rate shows instead of the live rate | App or carrier answered too slowly or failed. On Shopify, timeouts and errors trigger backup rates with no retry (Shopify docs). | Wait out Shopify's cache windows (15 minutes for successes, 30 seconds for errors), then retest. Compare the app's logs. |
| Product with no weight quotes oddly | On Shopify, a product with no weight counts as zero. One WooCommerce plugin estimates a class from density when none is set. | Audit every freight SKU for weight, dimensions and class |
| Quote differs from the carrier invoice | Shipment details or add-ons differed from what was quoted (one plugin listing). A class set before a docket change is also worth rechecking. | Compare quoted weight, dimensions, class and accessorials with the bill of lading |
| Whole cart rates as freight | One LTL-tagged item sends the whole cart LTL in at least one plugin (listing checked 2026-11-26) | Test a cart with one freight item and several parcel items |
| Checkout will not complete for a freight cart | One freight plugin listing says checkout is blocked when no freight price is available | Decide whether you want a fallback, a quote request or a block |
| No shipping methods at all | A zone or method problem, not freight pricing | Check shipping zones and methods first, then escalate to a developer |

If no shipping methods appear at all, the problem is a zone or method setting, not freight pricing. A [INTERNAL LINK: WooCommerce checkout troubleshooting | purpose: /woocommerce-checkout-not-working-fix/] walkthrough covers that case.

[H3: What did the early 2026 Shopify incident show?]

ShipperHQ's incident report says Shopify ended third-party rate requests early between 2026-02-24 and 2026-03-12. Stores saw no rates or backup rates, and all third-party rate providers were affected. ShipperHQ says the slowest carriers, including small-package with dates and some LTL, were hit hardest.

ShipperHQ states the fix came on 2026-03-12. This post relies on that vendor report alone, so treat the cause as the vendor's account.

The lesson is monitoring, not blame. Count backup-rate orders so you spot a gap fast.

[H3: Should checkout show a backup rate or block the order?]

That is a design choice. One plugin listing offers backup rates, and another blocks checkout when no freight price is available. Both were checked on 2026-11-26.

Virtina's view: use a backup only if its price is safe to honor. Otherwise route the buyer to a quote request.

[BODY IMAGE]

[H2: Should you show live freight rates or ask for a quote?]

Show live rates when your product data is clean and your carriers are supported. Ask for a quote when freight is custom, crated, multi-stop or hard to class. That is Virtina's view, drawn from the failure modes above, not a sourced rule.

[H3: When does a quote request win?]

A quote request wins in four cases: unreliable class data, crated or oversize loads, multi-stop delivery, and negotiated one-off pricing. Each one breaks the assumption behind a live rate, which is clean and standard data.

A request for quote also keeps a wrong number off the order. A [INTERNAL LINK: WooCommerce B2B pricing setup | purpose: /woocommerce-b2b-pricing-and-access-setup/] covers the quote-request side of that choice.

[H3: What does a hybrid checkout look like?]

One BigCommerce agency documents a hybrid pattern. Checkout offers a Freight option plus a comment box. The buyer names a freight company, or leaves the box blank to request a quote.

That is one documented pattern, not industry practice. The agency's post is undated.

**Decision rule:** If your class data is unreliable, quote first and fix the data second.

[H2: How do you test freight quotes before launch and keep them accurate?]

Test freight quotes by rating real shipments in your checkout and comparing each result with the carrier's own quote. After delivery, compare the quote with the invoice too. The list below is Virtina's recommendation, and your team sets the sample size.

[H3: What belongs on the pre-launch checklist?]

- Every freight product has weight, length, width and height.
- Each class was checked against the current NMFC after the latest docket.
- Trigger rules are written down, such as minimum weight and freight-only products.
- Carrier accounts are connected and tested with real credentials.
- Accessorial options appear and reach the carrier request.
- Backup behavior is chosen (fallback rate, quote request or block) and tested by forcing a failure.
- A mixed parcel and freight cart is tested.
- Block and classic checkout are both tested if your store offers both.
- A sample of real shipments is rated in checkout, compared with the carrier's quote, then compared with the invoice after delivery.
- The next docket review has a date on the calendar.

[H3: How do you monitor quotes after launch?]

Count how often checkout shows a backup rate. Review invoice adjustments against the quotes. Re-run the data check after each NMFC docket.

Per ODFL, as of 2026-11-26, docket 2026-2 is scheduled for 2026-12-12. Put that date on your calendar now. These steps are recommendations, not a sourced standard.

[BODY IMAGE]

[H2: When should you bring in a developer?]

Bring in a developer when freight rules need custom logic that apps and plugins do not cover. Virtina's view is that five signals point that way. The list below shows them.

[H3: Which signals point to custom work?]

- Several ship-from locations feed one checkout.
- Weights and classes live in an ERP and must sync to the store.
- Pallet or packing logic is custom to your products.
- Orders route through a 3PL or warehouse system.
- The rating flow must differ by customer group.

[H3: What can Virtina do here?]

Virtina handles custom plugin development, integrations and B2B builds. Warehouse and 3PL connections sit with [INTERNAL LINK: order fulfillment services | purpose: /order-fulfillment-services-ecommerce/]. The wider store build sits with [INTERNAL LINK: B2B eCommerce development | purpose: /b2b-ecommerce-development/].

[H2: People Also Ask]

[H3: What does LTL mean in ecommerce shipping?]

LTL means less-than-truckload. It is palletized freight that shares trailer space with other shippers' freight. It does not need a whole truck.

[H3: What is an accessorial charge?]

An accessorial charge is an extra fee for a service or condition added to the base freight rate. Liftgate, residential and limited-access delivery are three examples listed in one plugin listing checked on 2026-11-26.

[H3: What is a bill of lading?]

A bill of lading is the shipping document that describes the freight and travels with it. NMFTA advises recording exact dimensions on every one.

[H2: Conclusion]

Start with the data. Weights, dimensions and current classes decide whether a live freight quote is honest. Then test the whole flow, from the carrier request to the invoice, and set a date to recheck.

ODFL lists the next NMFC docket as scheduled for 2026-12-12, as of 2026-11-26. If your freight rules need custom logic, a developer review of the rating flow is the next step.

[H2: Frequently asked questions]

**Do I need NMFC item numbers or only a freight class?**
Two WooCommerce plugin listings checked on 2026-11-26 ask for a freight class. One says to take it from the NMFC directory. Ask your carrier whether it also wants item numbers on shipping paperwork.

**Can I add a markup to freight quotes?**
One carrier-specific plugin listing checked on 2026-11-26 lists a markup option. Confirm the setting in any tool you evaluate, and tell buyers when a handling fee is included.

**Do LTL freight plugins work with the WooCommerce block checkout?**
One freight plugin listing checked says it works with block and classic checkout. Test any plugin on the checkout type your store runs.

**What store data does a freight rating plugin send out?**
One freight broker plugin listing says it sends cart and order data to an external server. Read the data and privacy notes of any rating tool before you install it.

[AUTHOR BIO]
