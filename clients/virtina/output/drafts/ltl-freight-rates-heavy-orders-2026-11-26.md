---
title: "How do you show LTL freight rates at checkout on a B2B store?"
client: virtina
date: 2026-11-26
slug: ltl-freight-rates-heavy-orders
stage: draft
format: B
brief: C:\content-intel\clients\virtina\output\briefs\ltl-freight-rates-heavy-orders-2026-11-26.md
author: Gigi JK
word_count: 2750
headlines:
  - "How do you show LTL freight rates at checkout on a B2B store?"
  - "LTL freight at checkout: how each platform gets rates to the cart"
  - "Why your B2B checkout shows the wrong freight cost, and what to fix first"
---

# How do you show LTL freight rates at checkout on a B2B store?

[FEATURED IMAGE: Warehouse manager checking a shrink-wrapped pallet beside a laptop showing a B2B checkout shipping step for LTL freight orders | concept: Realistic documentary photo of a warehouse manager beside a shrink-wrapped pallet at a loading dock, laptop open on a pallet or workbench showing a generic B2B checkout shipping step with no legible text. No logos, no readable prices.]

## Summary

Live LTL rates at checkout need clean product data, a rating app tied to your carrier accounts, and trigger rules. Per docs checked on 2026-11-26, WooCommerce, Shopify, Adobe Commerce and BigCommerce each reach live LTL rates through a third-party tool.

Accuracy then depends on current freight classes, accessorials such as liftgate, and how the app handles a slow carrier. If your data is not ready, a quote request is the safer checkout.

## Introduction

Heavy pallet goods often cannot ride parcel service. So many B2B stores fall back to a "call for a quote" line or a comment box at checkout. One BigCommerce agency documents this pattern.

This post helps you decide three things. Should you show live rates or ask for a quote? Which route fits your platform, and what should you fix first?

LTL means less-than-truckload: palletized freight that shares trailer space with other shippers. The scope is US domestic LTL. Platform and plan facts were checked on November 26, 2026, and the post gives no prices and recommends no carriers.

### Table of Contents

[TOC: Ship LTL or parcel | Product data | NMFC class changes | Platform options | Accessorial fees | Backup rate or wrong cost | Live rates or quote | Testing quotes | When to hire a developer | People also ask | Conclusion | Frequently asked questions]

## When should an order ship LTL instead of parcel?

[H2 id: when-ltl-or-parcel]

An order should ship LTL when your rules say it is too heavy or too bulky for parcel service. Each parcel carrier sets its own size and weight limits. Your store sets the trigger that sends a cart to freight.

Three trigger types are common: a minimum cart weight, freight-only products, and pallet quantities. One rating tool documents the first two (vendor documentation dated 2026-09-14). A pallet rule is one you define in your own store logic.

### Which products always ship as freight?

Some products are too large for parcel service even alone. You can flag a product, or a product group, as freight-only. One rating tool documents that option and triggers LTL whenever a flagged item is in the cart.

Flag these products once, at the product or group level. Then no cart can slip through at a parcel rate by accident.

### What happens when a cart mixes parcel and freight items?

Behavior differs by tool, so test it. One carrier-specific WooCommerce plugin listing says a single LTL-tagged item sends the whole cart LTL. One rating tool hides other carriers by default once LTL triggers.

Both describe one tool each, not a platform rule. Decide in advance whether you want that behavior, then confirm it in a test cart.

**Decision rule:** If any product cannot ride parcel, define its trigger before you choose an app.

## What product data does a store need before it can quote freight?

[H2 id: product-data-for-freight]

A store needs weight, dimensions and a freight class for every product it may ship by freight. Two WooCommerce plugin listings on WordPress.org, checked on 2026-11-26, require all three fields. This post names neither plugin.

### How is freight density calculated?

Density is weight divided by cubic feet. Cubic feet is length times width times height, in inches, divided by 1,728. That is the formula the carrier ODFL publishes.

Density is only part of the class decision, because item rules also apply. So this post prints no density-to-class table.

### What happens when the data is missing?

Missing data tends to produce a wrong quote, not an error message. One WooCommerce plugin listing says it estimates a class from density when none is set. Shopify's backup rates help page says a product with no weight counts as zero.

Both statements were checked on 2026-11-26. In both cases checkout can still show a price, and the price rests on a guess.

### Where should the data live?

Virtina's view: one system should own weights, dimensions and classes. That is usually the ERP or a product information system, which pushes the values to the store. Two copies of the same number drift apart.

An [ERP integration guide](https://virtina.com/ecommerce-erp-integration-netsuite-sap/) explains how that sync is planned. Plan it before you connect a rating app.

**Decision rule:** If you cannot say where the class lives, fix that before you quote live.

[BODY IMAGE: Warehouse worker measuring the height of a wrapped pallet with a tape measure to record dimensions for LTL freight rate quotes | concept: Realistic documentary photo of a warehouse worker measuring the height of a wrapped pallet with a tape measure, clipboard or handheld scanner in hand, scale visible. No logos, no readable figures.]

## Did the NMFC changes make your stored freight classes out of date?

[H2 id: nmfc-class-changes]

Possibly, because per carrier ODFL's summary about 2,000 commodity items moved to density-based classes on 2025-07-19. That does not mean your store is broken. It means classes set before that date are worth rechecking.

NMFC is the National Motor Freight Classification, the system behind freight classes. Classes keep moving, so a one-time check will age.

### Which dockets matter as of November 26, 2026?

As of 2026-11-26, [ODFL's class change summary](https://www.odfl.com/us/en/resources/freight-knowledge/odfl-blog/nmfc-class-changes/) lists docket 2025-2 on 2025-12-06 and docket 2026-1 on 2026-05-23. The same page shows docket 2026-2 as scheduled for 2026-12-12. It shows docket 2026-3 as proposed for 2027-01-23.

That is one carrier's summary. Confirm the dates with your own carrier, because proposed items can change.

### Hypothetical example: when the catalog and the real pallet disagree

This is a hypothetical example, not a client project or a real carrier rating. A catalog lists one pallet at 800 lb and 48 x 40 x 36 in. That is 69,120 cubic inches, or 40 cubic feet, so 20 lb per cubic foot.

The pallet as actually built and shipped is 48 in high. That is 92,160 cubic inches, about 53.3 cubic feet, so 15 lb per cubic foot.

ODFL's page lists lower densities in higher class numbers. So a carrier measuring the real pallet may rate it differently from the checkout quote.

The quote did what its data told it to. The data was wrong.

### How do you recheck a class?

NMFTA, the industry body behind the NMFC, says ClassIT+ is the official digital NMFC, and it needs a subscription. Its [ClassIT+ guidance](https://info.nmfta.org/nmfc-changes) advises shippers to review common commodities. It also tells them to update quoting and rating tools and coordinate with carriers.

NMFTA also advises recording exact dimensions on every bill of lading. That gives you a record to compare against the quote later.

## What can WooCommerce, Shopify, Adobe Commerce and BigCommerce do natively?

[H2 id: platform-ltl-options]

On the documentation checked on 2026-11-26, all four platforms reach live LTL rates through a third-party app, plugin or extension. The table gives the same four criteria for each platform. Adobe Commerce (Magento) is the platform Adobe documents on its Experience League pages.

| Platform | How LTL rates reach checkout | Plan or setup gate | What to verify |
|---|---|---|---|
| Shopify | Third-party app through Shopify's carrier service feature (Shopify developer docs) | Carrier-calculated shipping is on Advanced and Plus. Grow can add it for an extra monthly fee or on annual billing (Shopify Help Center). No fee amount stated. | The app's timeout handling, backup rates, a weight on every product, accessorial support |
| WooCommerce | LTL plugin or rating service. Core shipping classes group products for flat-style costs (WooCommerce docs). The WooCommerce Shipping extension lists no LTL carrier. | Some plugins need a paid API key after a trial (one listing) | Fallback rate or blocked checkout, block and classic checkout support, where product freight data lives |
| Adobe Commerce | Extension or rating service. Out-of-box carriers are UPS, USPS, FedEx and DHL (Adobe Experience League). | Per extension. Version support varies by extension. | That the extension supports your Adobe Commerce version, and where per-item class is stored |
| BigCommerce | Shipping provider app. BigCommerce checks its cache, then sends items, origin and destination to the provider's quote URL. One carrier per app (BigCommerce developer docs). | Not documented on the page checked | Ask the vendor about timeouts and fallback. The page checked states neither |

*Checked 2026-11-26. US LTL scope. Sources named in each cell. "Not documented" means the page checked is silent, not that the feature is missing.*

### How does LTL reach checkout on Shopify?

On Shopify, a third-party app delivers LTL rates through the carrier service feature. Carrier-calculated shipping is on Advanced and Plus plans. Grow stores can add it for an extra monthly fee or on annual billing (Shopify Help Center, checked 2026-11-26).

Shopify's developer docs set a timeout for each rate request by request volume. It is 10 seconds under 1,500 requests per minute, 5 seconds from 1,500 to 3,000, and 3 seconds above 3,000. Shopify says these values may change.

There is no retry. Timeouts and errors trigger backup rates. Successful responses are cached for 15 minutes, and errors for 30 seconds (Shopify developer docs, checked 2026-11-26).

B2B plan context sits in a [Shopify or BigCommerce wholesale](https://virtina.com/shopify-or-bigcommerce-for-wholesale/) comparison. Custom rating logic is development work, and [Shopify development services](https://virtina.com/platforms/shopify-development-services/) cover that.

### How does LTL reach checkout on WooCommerce?

On WooCommerce, an LTL plugin or a rating service supplies the freight rates. WooCommerce's shipping class doc covers flat-style costs only. The WooCommerce Shipping extension lists UPS, FedEx, USPS and DHL Express, with no LTL carrier (WooCommerce docs, checked 2026-11-26).

The freight plugin listings checked need a carrier account and an API key. Two WordPress.org listings checked quote one carrier each. One freight broker listing uses its own product spreadsheet instead of WooCommerce's product fields.

Custom freight rules are a job for [WooCommerce development services](https://virtina.com/platforms/woocommerce-development-services/). Test any plugin on your own catalog first.

### How does LTL reach checkout on Adobe Commerce?

On Adobe Commerce, LTL rates come from an extension or an outside rating service. Adobe's documentation lists UPS, USPS, FedEx and DHL as the out-of-box carriers. It lists no LTL carrier (Adobe Experience League, checked 2026-11-26).

Not listed does not mean impossible. One rating tool documents a per-item freight class field for Magento 2 only (vendor documentation dated 2026-09-14). Confirm your version is supported before you buy any extension.

Custom carrier work is development work, and [Magento development services](https://virtina.com/platforms/magento-development-services/) cover it.

### How does LTL reach checkout on BigCommerce?

On BigCommerce, a shipping provider app supplies the rates. BigCommerce checks its cache first, then sends the items, origin and destination to the provider's quote URL. It lists the quotes from lowest to highest.

Each provider app registers one carrier (BigCommerce developer docs, checked 2026-11-26). The page is silent on timeouts, fallback rates and plan limits. This post makes no claim either way, so ask any vendor you evaluate.

Teams that need a custom provider app often work with [BigCommerce development services](https://virtina.com/platforms/bigcommerce-development-services/).

[BODY IMAGE: Ecommerce manager at a desk comparing shipping app settings on a laptop with a printed list of carrier accounts for LTL freight | concept: Realistic documentary photo of an ecommerce manager at an office desk, laptop showing a settings screen with no legible text, a printed list of carrier accounts beside it. No logos.]

## How do liftgate, residential and inside delivery fees get into the quote?

[H2 id: accessorial-fees]

Accessorial fees reach the quote only if your rating tool requests them and checkout captures the buyer's delivery details. A loading dock or a home address decides which options apply. The rating tool then passes those options to the carrier.

One WooCommerce plugin listing supports liftgate, residential and limited-access options. A second listing offers liftgate and inside delivery add-ons. Both were checked on 2026-11-26.

Rating tools of this kind list the same kinds of options on their marketing pages. Ask each vendor for the exact list and how it reaches the carrier request.

### What can the buyer choose at checkout?

Virtina's view: ask plain questions at checkout. Does the delivery address have a dock? Is it a residential address or a business? Does the carrier need an appointment?

The app can then pass the right options to the carrier request. The fee amounts come back in the carrier or broker quote, and this post lists none.

### Where do Shopify and BigCommerce fall short on accessorials?

Per ShipperHQ's documentation, dated 2025-12-01, BigCommerce and Shopify do not natively support accessorial options at checkout. The documented workaround is to duplicate the LTL carrier once per accessorial. ShipperHQ describes that workaround as clunky.

That page may be out of date. Recheck with the rating tool you evaluate, because a different tool may handle it differently.

## Why does checkout show a backup rate or the wrong freight cost?

[H2 id: backup-rate-wrong-cost]

Checkout can show a backup rate when the rating tool fails or times out. A wrong cost often traces to missing or outdated product data. The table pairs each symptom with a likely cause and a safe first test.

### What do the common symptoms point to?

| Symptom | Likely cause | Safe first test |
|---|---|---|
| Flat or backup rate shows instead of the live rate | App or carrier answered too slowly or failed. On Shopify, timeouts and errors trigger backup rates with no retry (Shopify docs). | Wait out Shopify's cache windows (15 minutes for successes, 30 seconds for errors), then retest. Compare the app's logs. |
| Product with no weight quotes oddly | On Shopify, a product with no weight counts as zero. One WooCommerce plugin estimates a class from density when none is set. | Audit every freight SKU for weight, dimensions and class |
| Quote differs from the carrier invoice | Shipment details or add-ons differed from what was quoted (one plugin listing). A class set before a docket change is also worth rechecking. | Compare quoted weight, dimensions, class and accessorials with the bill of lading |
| Whole cart rates as freight | One LTL-tagged item sends the whole cart LTL in at least one plugin (listing checked 2026-11-26) | Test a cart with one freight item and several parcel items |
| Checkout will not complete for a freight cart | One freight plugin listing says checkout is blocked when no freight price is available | Decide whether you want a fallback, a quote request or a block |
| No shipping methods at all | A zone or method problem, not freight pricing | Check shipping zones and methods first, then escalate to a developer |

*Symptoms, likely causes and first tests. Sources are named in each cell, checked 2026-11-26.*

If no shipping methods appear at all, the problem is a zone or method setting, not freight pricing. A [WooCommerce checkout troubleshooting](https://virtina.com/woocommerce-checkout-not-working-fix/) walkthrough covers that case.

### What did the early 2026 Shopify incident show?

ShipperHQ's incident report says Shopify ended third-party rate requests early between 2026-02-24 and 2026-03-12. Stores saw no rates or backup rates, and all third-party rate providers were affected. ShipperHQ says the slowest carriers, including small-package with dates and some LTL, were hit hardest.

ShipperHQ states the fix came on 2026-03-12. This post relies on that vendor report alone, so treat the cause as the vendor's account.

The lesson is monitoring, not blame. Count backup-rate orders so you spot a gap fast.

### Should checkout show a backup rate or block the order?

That is a design choice. One plugin listing offers backup rates, and another blocks checkout when no freight price is available. Both were checked on 2026-11-26.

Virtina's view: use a backup only if its price is safe to honor. Otherwise route the buyer to a quote request.

[BODY IMAGE: Operations lead frowning at a laptop checkout page showing a no shipping rates available message for a pallet order | concept: Realistic documentary photo of an operations lead frowning at a laptop checkout page with a large red "No shipping rates available" banner. If the generator garbles the text, regenerate or show a plain red banner shape. No invented site name.]

## Should you show live freight rates or ask for a quote?

[H2 id: live-rates-or-quote]

Show live rates when your product data is clean and your carriers are supported. Ask for a quote when freight is custom, crated, multi-stop or hard to class. That is Virtina's view, drawn from the failure modes above, not a sourced rule.

### When does a quote request win?

A quote request wins in four cases: unreliable class data, crated or oversize loads, multi-stop delivery, and negotiated one-off pricing. Each one breaks the assumption behind a live rate, which is clean and standard data.

A request for quote also keeps a wrong number off the order. A [WooCommerce B2B pricing setup](https://virtina.com/woocommerce-b2b-pricing-and-access-setup/) covers the quote-request side of that choice.

### What does a hybrid checkout look like?

One BigCommerce agency documents a hybrid pattern. Checkout offers a Freight option plus a comment box. The buyer names a freight company, or leaves the box blank to request a quote.

That is one documented pattern, not industry practice. The agency's post is undated.

**Decision rule:** If your class data is unreliable, quote first and fix the data second.

## How do you test freight quotes before launch and keep them accurate?

[H2 id: test-freight-quotes]

Test freight quotes by rating real shipments in your checkout and comparing each result with the carrier's own quote. After delivery, compare the quote with the invoice too. The list below is Virtina's recommendation, and your team sets the sample size.

### What belongs on the pre-launch checklist?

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

### How do you monitor quotes after launch?

Count how often checkout shows a backup rate. Review invoice adjustments against the quotes. Re-run the data check after each NMFC docket.

Per ODFL, as of 2026-11-26, docket 2026-2 is scheduled for 2026-12-12. Put that date on your calendar now. These steps are recommendations, not a sourced standard.

[BODY IMAGE: Shipping coordinator comparing a carrier invoice with a checkout freight quote at a dock office desk to test LTL rate accuracy | concept: Realistic documentary photo of a shipping coordinator at a dock office desk comparing a printed carrier invoice with a checkout quote on a laptop, pen in hand. No readable prices.]

## When should you bring in a developer?

[H2 id: when-to-hire-developer]

Bring in a developer when freight rules need custom logic that apps and plugins do not cover. Virtina's view is that five signals point that way. The list below shows them.

### Which signals point to custom work?

- Several ship-from locations feed one checkout.
- Weights and classes live in an ERP and must sync to the store.
- Pallet or packing logic is custom to your products.
- Orders route through a 3PL or warehouse system.
- The rating flow must differ by customer group.

### What can Virtina do here?

Virtina handles custom plugin development, integrations and B2B builds. Warehouse and 3PL connections sit with [order fulfillment services](https://virtina.com/order-fulfillment-services-ecommerce/). The wider store build sits with [B2B eCommerce development](https://virtina.com/b2b-ecommerce-development/).

## People Also Ask

### What does LTL mean in ecommerce shipping?

LTL means less-than-truckload. It is palletized freight that shares trailer space with other shippers' freight. It does not need a whole truck.

### What is an accessorial charge?

An accessorial charge is an extra fee for a service or condition added to the base freight rate. Liftgate, residential and limited-access delivery are three examples listed in one plugin listing checked on 2026-11-26.

### What is a bill of lading?

A bill of lading is the shipping document that describes the freight and travels with it. NMFTA advises recording exact dimensions on every one.

## Conclusion

Start with the data. Weights, dimensions and current classes decide whether a live freight quote is honest. Then test the whole flow, from the carrier request to the invoice, and set a date to recheck.

ODFL lists the next NMFC docket as scheduled for 2026-12-12, as of 2026-11-26. If your freight rules need custom logic, a developer review of the rating flow is the next step.

## Frequently asked questions

### Do I need NMFC item numbers or only a freight class?

The two WooCommerce plugin listings checked on 2026-11-26 ask for a freight class, and one says to take it from the NMFC directory. Ask your carrier whether it also wants item numbers on shipping paperwork.

### Can I add a markup to freight quotes?

One carrier-specific plugin listing checked on 2026-11-26 lists a markup option. Confirm the setting in any tool you evaluate, and tell buyers when a handling fee is included.

### Do LTL freight plugins work with the WooCommerce block checkout?

One freight plugin listing checked says it works with block and classic checkout. Test any plugin on the checkout type your store runs.

### What store data does a freight rating plugin send out?

One freight broker plugin listing says it sends cart and order data to an external server. Read the data and privacy notes of any rating tool before you install it.

<!-- BUILD NOTES
- Author: Gigi JK (WP user 9). No ChatSKU, no competitor agency, no plugin or carrier recommendations. Format B per brief (confirm B in fewer than 3 of 44254, 44225, 44143, 44098, else relabel A, nothing else changes).
- Summary is "## Summary" (brief locks its text and omits Key Takeaways). In the markers file it is [SUMMARY].
- Alt texts live in clients/virtina/output/research/ltl_freight_alts.json (keys featured, body1..body4), each 80-150 chars (hand count 126, 126, 127, 115, 126). Recount by script.
- Four body images: after product-data-for-freight, platform-ltl-options, backup-rate-wrong-cost, test-freight-quotes. Allowed only if the built page is 2,500+ words. If under, cut body2 first.
- Internal links (10, all body, none in Summary, Introduction, PAA, Conclusion, FAQ): /ecommerce-erp-integration-netsuite-sap/, /shopify-or-bigcommerce-for-wholesale/, /platforms/shopify-development-services/, /platforms/woocommerce-development-services/, /platforms/magento-development-services/, /platforms/bigcommerce-development-services/, /woocommerce-checkout-not-working-fix/, /woocommerce-b2b-pricing-and-access-setup/, /order-fulfillment-services-ecommerce/, /b2b-ecommerce-development/. Publisher must confirm each returns 200 with redirects NOT followed (blocker B3).
- External links (2): info.nmfta.org/2025-nmfc-changes (anchor ClassIT+ guidance) and odfl.com nmfc-class-changes (anchor ODFL's class change summary). Neither is a platform or competitor domain. Platform facts are plain-text cites.
- FAQ: 4 questions, one-line answers. In the markers file they are **Question** line plus one answer line so the builder emits the vfaq details accordion. Publisher adds FAQPage JSON-LD (as fix_elogic_faq_44254.py does) mirroring the 4 visible answers word for word.
- Meta title: LTL Freight Rates at Checkout for B2B Stores | Virtina (54 chars)
- Meta description: Show LTL freight rates at checkout on WooCommerce, Shopify, BigCommerce or Adobe Commerce. See the data, plan limits, and checks that keep quotes accurate. (155 chars)
- Focus keyword: LTL freight rates at checkout
- Category: publisher must query categories and set an existing one (44098 went out Uncategorized).
- Publish-day recheck (B4): Shopify plan wording, ShipperHQ accessorial doc (2025-12-01), ODFL docket list. If publishing after 2026-12-12, reword the 2026-2 docket sentences (Q3 dockets H3, Q8 monitoring H3, Conclusion) from scheduled to past tense.
- Items I added beyond the brief wording, for editor confirmation: (1) "NMFC is the National Motor Freight Classification" definition. (2) "NMFTA, the industry body behind the NMFC". (3) "Adobe Commerce (Magento) is the platform Adobe documents on its Experience League pages". (4) Q2 sentence "Density is only part of the class decision, because item rules also apply" (from the C9 caveat). (5) "palletized freight that shares trailer space" definition (brief flagged human confirm).
- Hypothetical arithmetic checked: 48x40x36=69,120 in3 /1,728=40 ft3, 800/40=20. 48x40x48=92,160 /1,728=53.33, 800/53.33=15.0.
-->
