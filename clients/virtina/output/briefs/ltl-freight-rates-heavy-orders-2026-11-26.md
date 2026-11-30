---
title: "How do you show LTL freight rates at checkout on a B2B store?"
client: virtina
date: 2026-11-26
topic: Showing LTL (pallet and heavy-item) freight rates at checkout on a B2B store, by platform, with data readiness and failure diagnosis
audience: B2B ecommerce managers at manufacturers, distributors and wholesalers who ship pallets or heavy items (US domestic LTL)
stage: brief
slug: ltl-freight-rates-heavy-orders
research: clients/virtina/output/research/ltl-freight-rates-heavy-orders-2026-11-26.md
format: B (conversational Q&A body inside the standard frame)
author: Gigi JK (WP user 9)
---

# Brief: How do you show LTL freight rates at checkout on a B2B store?

Fact source: the research file above. "C#" below means that file's section 4 register number (the research file's prose cross-references in sections 1 and 3 use some wrong C-numbers, for example it calls the intuitsolutions pattern "C12" and the Shopify incident "C14". Always trust the register table: incident = C13, Shopify API = C11, agency pattern = C21).
Checked-as-of date for every platform and plan fact: 2026-11-26. Recheck on publish day.

## 0. Status and blockers (read first)

Brief is ready for drafting. The article is NOT READY FOR PUBLICATION until these are cleared (master manual section 17):

| # | Blocker | Gate | Owner / fix |
|---|---|---|---|
| B1 | Posts 10635 (`future-of-b2b-ecommerce`) and 28718 (`woocommerce-guide`) were NOT opened. This run has no fetch or Bash tool. Local snapshot `virtina-corpus-2026-11-04.json` contains only one "LTL" hit (post 15147, passing "warehouse pickup and LTL freight"). It also contains generic lines ("live freight and shipment tracking", "advanced shipping including carrier optimization and freight management") whose source posts I could not identify. A `site:virtina.com` web search returned nothing from virtina.com. | Uniqueness (MUST-FOLLOW 1) | Orchestrator: fetch `https://virtina.com/wp-json/wp/v2/posts/10635?_fields=title,content` and `/28718`, grep for LTL, freight, pallet. If either has a dedicated freight section, report back before drafting. Likelihood of a conflict is low (passing mentions). |
| B2 | `uniqueness-audit-2026-11-26.md` and `competitor-analysis-2026-11-26.md` do not exist (MUST-FOLLOW 1 and 4c). The uniqueness result is recorded in section 3 below for copying. The competitor file needs live SERP fetches I cannot do. | Pre-publish checklist | Orchestrator or researcher. Facts for it are in research section 6. |
| B3 | Redirect-not-followed 200 check for all 10 internal URLs and 2 external URLs. BigCommerce page (id 10168) was not re-fetched on 2026-11-26. | Gate 2, 3 | Publisher, before any PUT. |
| B4 | Publish-day recheck: Shopify plan wording (C10), ShipperHQ accessorial doc (C14, dated 2025-12-01), ODFL docket list (C8). If publishing after 2026-12-12, the 2026-2 docket is no longer "scheduled" and the sentence must change. | Gate 1, 7, 8 | Creator at draft, publisher at push. |
| B5 | No approved first-party freight case exists. The worked example stays labelled hypothetical. | Gate 4 | Locked. Ask the user only if they want a real case swapped in. |
| B6 | Human editorial approval before going live. | Gate 10 | User. |

Decisions I need the orchestrator to relay to the user:
1. **FAQ count conflict.** MUST-FOLLOW 4b says 6 to 8 FAQs. The master manual says no forced FAQ counts and FAQs add only new questions. Manual wins per standing instruction, so this brief locks **4 FAQs**, all evidence-backed, plus 3 PAA. If the user wants more, each added question needs a sourced answer.
2. **External links.** Rule is max 2 and never competitor or platform-vendor domains. Locked externals: NMFTA and ODFL (neither is a platform). All platform, plan and plugin facts are cited in plain text with the page name and "checked 2026-11-26". Trade-off: readers cannot click through to Shopify, Adobe, BigCommerce or WooCommerce docs. If the user wants those links, that needs an explicit exception to MUST-FOLLOW 6.
3. **Featured image size conflict inside MUST-FOLLOW.** Section 3 says displayed 1340x512 (2.617:1), file at least 1895 px wide. Section 9 checklist and visual-specs.md still say 1309x500. Same ratio. I follow section 3 (newer). One native 2.617:1 crop at 1895 to 2000 px wide satisfies both. Body-image quality: section 3 says JPEG q90+, section 9 and visual-specs say q94. Use q94, 4:4:4.
4. **Demand is unquantified** (research says weak, no Trends run). Not a gate, but do not describe the topic as high-volume anywhere.

## 1. Thesis

> A B2B store can show trustworthy LTL rates at checkout only when its product freight data, rating app and trigger rules are ready, so decide whether your data can support a live quote before you pick a plugin or a platform route.

Not a "which plugin is best" article. Plugin and carrier names are never recommended.

## 2. Why this angle, why now, why Virtina

- **Why this angle (scored, 1 to 5):** Angle 1, "data readiness and failure diagnosis before plugin choice" (originality 5, audience fit 5, brand fit 4, evidence 4). Angle 2, "NMFC class change alert" (originality 5, audience fit 3, brand fit 3, evidence 3: ODFL-only for dates, no NMFTA specifics). Angle 1 wins. The NMFC change is folded in as one H2 so it supports the thesis rather than becoming a news post.
- **Gap (from research sections 1 and 6):** none of the 4 vendor and agency pages fetched covers the NMFC density change, backup-rate and timeout failure, quote-vs-invoice validation, or when a quote request beats live rates. Vendors have no reason to say when not to use live rates. Virtina has no post or page on LTL rating (closest: 36560 and 37009 parcel shipping methods, 42393 treats freight only as an RFQ trigger, 32043 generic checkout tips).
- **Why now:** (a) ODFL's summary lists NMFC docket 2026-2 as scheduled for 2026-12-12 and 2026-3 as proposed for 2027-01-23, so classes keep moving; (b) ShipperHQ documented a Shopify-side rate-request cutoff from 2026-02-24 to 2026-03-12, so the failure mode is recent.
- **Why Virtina:** brand themes 1 (B2B done right), 5 (platform fit for the real use case) and 6 (fix revenue-leaking checkout issues). Platform-neutral with stated opinions, which brand.md demands. Virtina may state its factual services (custom plugin development, integrations, platform development) as a next step. It may NOT claim freight-rating projects, results or clients. None are approved.

## 3. Format choice and uniqueness record

### Format
1. **Chosen: Format B (conversational Q&A body) inside the standard frame** (H1, byline, featured image, Summary, Introduction, TOC, body, PAA, Conclusion, FAQ, bio).
2. **Reason (one sentence):** The research already lists 12 verbatim reader questions, each answer raises the next one (data, so classes, so platform, so fees, so failures), and chat-style decision topics are Format B territory in MUST-FOLLOW 11.
3. **Recency check, last 10 posts (inventory is stale to 2026-09-09; from recent briefs):** 44243 D, 44119 A, 43921 A, 43907 C (logged as C in the 2026-11-19 brief; the orchestrator note says D, please confirm), 43893 D (refresh preview), 43876 A. **Unconfirmed formats: 44254, 44225, 44143, 44098.** B appeared in 43863 and 43845, which are now outside the 10-post window, so B is at 0 of 10.
4. **Overused or at risk, skipped:** A is at 3 of 10 (44119, 43921, 43876), the ceiling, so skipped. D is at 2 (44243, 43893) and a third unconfirmed D would breach it, and the user wants rotation, so skipped. C skipped (no defensible ranked list). E skipped (not contrarian). F skipped (no client result may be named).
5. **Caveat:** if the publisher confirms B in 3 or more of 44254, 44225, 44143, 44098, switch label to A with the same outline. Only the label changes.
6. **Format B obligations for the creator:** H1 is a question. Every body H2 is a verbatim reader question. Each H2 opens with a direct answer in the first sentence, then 2 to 4 short paragraphs and H3s where it passes 200 words. TOC is built from the question H2s. One body image every 2 to 3 questions. Borrow one Format D habit: end Q1, Q2, Q7 with a one-sentence decision rule ("If X, then Y"). Never end with "it depends".

### Uniqueness record (MUST-FOLLOW 1; provisional until B1 clears)
- **Pre-check 0 (pages):** no page owns the keyword. 37686 `order-fulfillment-services-ecommerce` matched on slug and H1 (3PL, EDI), not on LTL rating. 36749 title-mismatch rule applied (slug and H1, not title).
- **CHECK 1 title:** no existing title shares 3 consecutive content words with "show LTL freight rates at checkout". PASS. (Nearest: `b2b-ecommerce-checkout-best-practices`, shares only "checkout".)
- **CHECK 2 slug** `ltl-freight-rates-heavy-orders`: shares one word ("orders") with `standing-orders-plugin-or-custom-build`; no other overlap with the slugs listed in the inventory, addenda, local corpus snapshots, or briefs I could read. One shared word is under the 2-word failure line. PASS. Slug deliberately omits `b2b`, `checkout`, `shipping`, `woocommerce` (all collide with existing slugs).
- **CHECK 3 primary keyword** "LTL freight rates at checkout": not claimed. PASS.
- **CHECK 4 angle:** closest are 36560/37009 (parcel, merchant-set table rates), 42393 (freight only as RFQ reason), 32043 (generic), 44143 (no shipping methods at all), 37686 (3PL service page), 15147 (one passing LTL clause). None argues or covers this. PASS, pending B1 for 10635 and 28718.
- **CHECK 5 cluster:** shipping/checkout cluster about 4 properties, none on LTL. Under 5. PASS (borderline on the general cluster, sub-niche is empty).
- **Phrasing guard:** do not reuse rows or sentences from 43907's 11-row B2B table (8-gram rule). Strip `<style>` and inline style before running the 8-gram diff (known false-positive source).

## 4. Audience and intent

- **Reader:** ecommerce manager or director at a US manufacturer, distributor or wholesaler. Already knows ERP, 3PL, RFQ, WMS vocabulary. Does not need LTL explained at length. May not know freight class mechanics or what their platform natively does.
- **State of mind:** has heavy SKUs, currently showing "call for a quote" or a comment box, or has a live quote that disagrees with the carrier's invoice. Wants to decide route and fix accuracy.
- **Intent:** informational + troubleshooting + decision, mid-funnel. One purpose: get accurate LTL rates to checkout or choose not to.
- **Scope statement (put in Introduction):** US domestic LTL, platform and plan facts checked 2026-11-26, no prices, no carrier recommendations.

## 5. Structure (locked H2 order, wording and first sentences)

Target 2,600 to 2,900 words (pillar-length, justified by 4 platforms, 2 tables, checklist). Paragraphs max 3 sentences, sentences max 20 words, no em dashes in any form, no semicolons, sentence-case headings, 6+ H3s (plan has 20). Template D wrappers for H2s, H3 style `<h3 style="color:#43627f;font-size:22px;">`.

**H1:** How do you show LTL freight rates at checkout on a B2B store?
**Byline:** Gigi JK. Category line and date line per Template (publisher sets category, see section 11). Add visible "Platform facts checked November 26, 2026" in the Introduction and in table captions. Visible "Updated" date only if the publisher actually revises.

**Featured image** (1340x512 displayed).

### Summary block (Template A), locked text
Paragraph 1: "Live LTL rates at checkout need clean product data, a rating app tied to your carrier accounts, and trigger rules. Per docs checked on 2026-11-26, WooCommerce, Shopify, Adobe Commerce and BigCommerce each reach live LTL rates through a third-party tool."
Paragraph 2: "Accuracy then depends on current freight classes, accessorials such as liftgate, and how the app handles a slow carrier. If your data is not ready, a quote request is the safer checkout."
Key Takeaways block: **omit.** The Summary already carries the answer, and the manual forbids repeating it. Do not add it.

### Introduction (Template B), about 110 words
Beats: (1) the pattern, heavy goods cannot ship parcel so many stores fall back to "call for a quote" or a comment box (C21, "one BigCommerce agency documents this pattern", no domain link, no 150 lb figure); (2) what the reader will be able to decide (live rates vs quote, which route, what to fix first); (3) scope statement and checked date; (4) define LTL once: "less-than-truckload, palletized freight that shares trailer space with other shippers" (definitional, low risk, human to confirm). No stat, no Virtina claim, no links.

### TOC (Template C, `toc-working-template.html`), 12 items
The 9 body questions, People also ask, Conclusion, Frequently asked questions. Ids: `when-ltl-or-parcel`, `product-data-for-freight`, `nmfc-class-changes`, `platform-ltl-options`, `accessorial-fees`, `backup-rate-wrong-cost`, `live-rates-or-quote`, `test-freight-quotes`, `when-to-hire-developer`, `people-also-ask`, `conclusion`, `faq`.

### Q1. When should an order ship LTL instead of parcel? (id `when-ltl-or-parcel`)
- **Locked first sentence:** "An order should ship LTL when your rules say it is too heavy or too bulky for parcel service."
- Points: each parcel carrier sets its own size and weight limits (no number, FedEx 150 lb figure dropped: it rests only on EasyPost, C20, and the carrier-primary check failed). The store sets the trigger. Trigger types: minimum cart weight, freight-only products, pallet quantities (C15: "triggered by a minimum weight threshold or by freight-only products", as how one rating tool works, no 150 lb).
- H3 "Which products always ship as freight?" Freight-only flags per product or group (C15, framed as one tool's behavior).
- H3 "What happens when a cart mixes parcel and freight items?" One carrier-specific plugin listing says one LTL-tagged item sends the whole cart LTL (C3). One rating tool hides other carriers by default once LTL triggers (C15). Both framed as individual tool behavior, not platform behavior.
- Close with a decision line: "If any product cannot ride parcel, define its trigger before you choose an app."
- Link: none.

### Q2. What product data does a store need before it can quote freight? (id `product-data-for-freight`)
- **Locked first sentence:** "A store needs weight, dimensions and a freight class for every product it may ship by freight."
- Evidence: two WooCommerce plugin listings on WordPress.org require these three fields (C3, C4). Name neither plugin.
- H3 "How is freight density calculated?" Weight divided by cubic feet. Cubic feet is length x width x height in inches divided by 1,728 (C9, per ODFL, linked). Do NOT publish a density-to-class table.
- H3 "What happens when the data is missing?" One plugin listing says it estimates a class from density if none is set (C3). Shopify's backup-rates help page says a product with no weight counts as zero (C12, plain-text attribution). Missing data produces a wrong quote, not an error.
- H3 "Where should the data live?" Virtina recommendation (labelled as such, not a sourced fact): one owner for weights, dimensions and classes, usually the ERP or PIM, pushed to the store. One of the 10 internal links goes here.
- Decision line: "If you cannot say where the class lives, fix that before you quote live."
- Link 1: ERP integration guide, `/ecommerce-erp-integration-netsuite-sap/` (44225).
- **Image 1 after this H2** (see section 9).

### Q3. Did the NMFC changes make your stored freight classes out of date? (id `nmfc-class-changes`)
- **Locked first sentence:** "Possibly, because per carrier ODFL's summary about 2,000 commodity items moved to density-based classes on 2025-07-19."
- Say plainly: this does not mean your store is broken. It means classes set before that date are worth rechecking. Attribute the number and date to ODFL (C6), not NMFTA. **Do not use** the "13 tiers replaced 11, adding classes 50 and 55" detail: it reads wrong against standard class lists and rests on one carrier page.
- H3 "Which dockets matter as of 2026-11-26?" ODFL's summary (C8): 2025-2 on 2025-12-06, 2026-1 on 2026-05-23, 2026-2 scheduled 2026-12-12, 2026-3 proposed for 2027-01-23. Use words "scheduled" and "proposed". Attribute "as of 2026-11-26, per ODFL". Do not describe contents beyond what the register says.
- H3 "Hypothetical example: when the catalog and the real pallet disagree" (locked content below).
- H3 "How do you recheck a class?" NMFTA says ClassIT+ is the official digital NMFC (needs a subscription), advises reviewing common commodities, updating quoting and rating tools, coordinating with carriers, and recording exact dimensions on every bill of lading (C7). Link NMFTA here.
- Links: NMFTA (external 1) at "ClassIT+ guidance"-type anchor, ODFL (external 2) at the docket sentence. Anchors are noun phrases, `target="_blank" rel="noopener noreferrer"`.
- **Locked hypothetical, label in the H3 and in the first sentence ("This is a hypothetical example, not a client project or a real carrier rating"):** A catalog lists one pallet at 800 lb and 48 x 40 x 36 in. That is 69,120 cubic inches, or 40 cubic feet, so 20 lb per cubic foot. The pallet as actually built and shipped is 48 in high. That is 92,160 cubic inches, about 53.3 cubic feet, so 15 lb per cubic foot. ODFL's page lists lower densities in higher class numbers, so a carrier measuring the real pallet may rate it differently from the checkout quote. State no class number, no price, no percentage, no outcome. Close: "The quote did what its data told it to. The data was wrong." (rewrite freely, keep meaning). Arithmetic check: 48x40x36=69,120; /1,728=40; 800/40=20. 48x40x48=92,160; /1,728=53.33; 800/53.33=15.0.

### Q4. What can WooCommerce, Shopify, Adobe Commerce and BigCommerce do natively? (id `platform-ltl-options`)
- **Locked first sentence:** "On the documentation checked on 2026-11-26, all four platforms reach live LTL rates through a third-party app, plugin or extension."
- Use "Adobe Commerce (Magento)" on first mention, then "Adobe Commerce". Never "cannot" without "natively", the page and the date.
- **Table (Template N), 4 rows, same four criteria for each. Column headers:** Platform | How LTL rates reach checkout | Plan or setup gate | What to verify. Row order: Shopify, WooCommerce, Adobe Commerce, BigCommerce. Cell content locked below. Caption: "Checked 2026-11-26. US LTL scope. Sources named in each cell. 'Not documented' means the page checked is silent, not that the feature is missing."

| Platform | How LTL rates reach checkout | Plan or setup gate | What to verify |
|---|---|---|---|
| Shopify | Third-party app through Shopify's carrier service feature (Shopify developer docs, C11) | Carrier-calculated shipping is on Advanced and Plus. Grow can add it for an extra monthly fee or on annual billing (Shopify Help Center, C10). No fee amount stated. | The app's timeout handling, backup rates, a weight on every product, accessorial support |
| WooCommerce | LTL plugin or rating service. Core shipping classes group products for flat-style costs (WooCommerce docs, C1). The WooCommerce Shipping extension lists no LTL carrier (C2). | Some plugins need a paid API key after a trial (one listing, C3) | Fallback rate or blocked checkout, block and classic checkout support, where product freight data lives |
| Adobe Commerce | Extension or rating service. Out-of-box carriers are UPS, USPS, FedEx and DHL (Adobe Experience League, C17). | Per extension. Version support varies by extension. | That the extension supports your Adobe Commerce version, and where per-item class is stored |
| BigCommerce | Shipping provider app. BigCommerce checks its cache, then sends items, origin and destination to the provider's quote URL. One carrier per app (BigCommerce developer docs, C18). | Not documented on the page checked | Ask the vendor about timeouts and fallback. The page checked states neither |

- H3 "How does LTL reach checkout on Shopify?" Plan gating (C10), timeouts 10 s under 1,500 requests per minute, 5 s at 1,500 to 3,000, 3 s above 3,000, no retry, timeouts and errors trigger backup rates, successes cached 15 minutes, errors 30 seconds (C11, Shopify developer docs, "Shopify says these may change"). Link: `/shopify-or-bigcommerce-for-wholesale/` (43907) at a clause about B2B plan context, and Shopify development services page (one factual sentence: custom rating logic is development work).
- H3 "How does LTL reach checkout on WooCommerce?" Plugin pattern: carrier account plus API key, one carrier per plugin in at least one listing (C3, C4), broker design with its own product spreadsheet (C5). Name no plugins. Link: WooCommerce development services.
- H3 "How does LTL reach checkout on Adobe Commerce?" Out-of-box list (C17). "Not listed is not impossible": extensions exist, one rating tool documents a per-item class field for Magento 2 only (C15, ShipperHQ doc dated 2026-09-14, "one vendor's behavior"). Link: Magento development services.
- H3 "How does LTL reach checkout on BigCommerce?" Mechanism (C18). **Say the doc is silent on timeout, fallback and plan limits. Make no claim either way.** Link: BigCommerce development services.
- **Image 2 after this H2.**

### Q5. How do liftgate, residential and inside delivery fees get into the quote? (id `accessorial-fees`)
- **Locked first sentence:** "Accessorial fees reach the quote only if your rating tool requests them and checkout captures the buyer's delivery details."
- Evidence: one WooCommerce plugin listing supports liftgate, residential and limited-access options (C3). Per ShipperHQ's documentation (dated 2025-12-01, may be out of date), BigCommerce and Shopify do not natively support accessorial options at checkout, and the workaround is duplicating the LTL carrier per accessorial, which ShipperHQ treats as clumsy (C14). Marketing pages of rating tools list more accessorials, but they are inconsistent and vendor-authored, so use C16 only for "tools of this kind list these options", no counts.
- H3 "What can the buyer choose at checkout?" Virtina recommendation (labelled): ask plain questions (dock or no dock, residential or business, appointment needed) so the app can pass the right options. No fee amounts, no ranges.
- H3 "Where do Shopify and BigCommerce fall short on accessorials?" Only C14, attributed, dated, with the "may be out of date, recheck with your tool" caveat.
- No dollar figures. No "$75 to $150".

### Q6. Why does checkout show a backup rate or the wrong freight cost? (id `backup-rate-wrong-cost`)
- **Locked first sentence:** "Checkout can show a backup rate when the rating tool fails or times out." Second sentence: "A wrong cost often traces to missing or outdated product data."
- **Diagnostic table (Template N, second table; troubleshooting needs symptom, cause, safe test, escalation).** Columns: Symptom | Likely cause (source) | Safe first test. Rows:
  1. Flat or backup rate shows instead of the live rate | App or carrier answered too slowly or failed. On Shopify, timeouts and errors trigger backup rates with no retry (C11, C12). | Retest in the same session after Shopify's cache windows (15 minutes for successes, 30 seconds for errors, C11). Compare logs from the app.
  2. Product with no weight quotes oddly | On Shopify, a product with no weight counts as zero (C12). One Woo plugin estimates a class from density when none is set (C3). | Audit every freight SKU for weight, dimensions and class.
  3. Quote differs from the carrier invoice | Shipment details or add-ons differed from what was quoted (C3). Stale class (C6, C7). | Compare quoted weight, dimensions, class and accessorials with the bill of lading.
  4. Whole cart rates as freight | One LTL-tagged item sends the whole cart LTL in at least one plugin (C3). | Test a cart with one freight item and several parcel items.
  5. Checkout will not complete for a freight cart | One freight plugin listing says checkout is blocked when no freight price is available (C5). | Decide whether you want a fallback, a quote request or a block (below).
  6. No shipping methods at all | A zone or method problem, not freight pricing | Link: WooCommerce checkout troubleshooting, `/woocommerce-checkout-not-working-fix/` (44143). Escalate to Q9.
- H3 "What did the early 2026 Shopify incident show?" Per ShipperHQ's incident report, Shopify ended third-party rate requests early from 2026-02-24 to 2026-03-12, causing no rates or backup rates for all third-party rate providers, with the slowest carriers (small-package with dates, some LTL) hit hardest, and ShipperHQ states the fix came on 2026-03-12 (C13). Attribute every sentence to ShipperHQ. **Do not state as fact that Shopify caused it or that Shopify confirmed it.** The lesson is monitoring, not blame.
- H3 "Should checkout show a backup rate or block the order?" It is a design choice: one plugin listing offers backup rates (C3), another blocks (C5). Virtina recommendation (labelled): use a backup only if its price is safe to honor, otherwise route to a quote request.
- Link 7: WooCommerce checkout troubleshooting (in the row above, no duplicate link).
- **Image 3 after this H2.**

### Q7. Should you show live freight rates or ask for a quote? (id `live-rates-or-quote`)
- **Locked first sentence:** "Show live rates when your product data is clean and your carriers are supported." Second: "Ask for a quote when freight is custom, crated, multi-stop or hard to class." Both are Virtina's recommendation (inference), labelled "our view" without "our" in any anchor.
- H3 "When does a quote request win?" Unreliable class data, crated or oversize loads, multi-stop, negotiated one-off pricing. State the decision conditions, not "it depends".
- H3 "What does a hybrid checkout look like?" One documented pattern: a Freight option with a comment box where the buyer names a freight company or leaves it blank for a quote (C21, one BigCommerce agency, undated, "one documented pattern, not industry practice"). Do not link or name the agency. Do not use the 150 lb figure.
- Link 8: quote-request context, `/woocommerce-b2b-pricing-and-access-setup/` (42393), anchor "WooCommerce B2B pricing setup".
- Decision line: "If your class data is unreliable, quote first and fix the data second."

### Q8. How do you test freight quotes before launch and keep them accurate? (id `test-freight-quotes`)
- **Locked first sentence:** "Test freight quotes by rating real shipments in your checkout and comparing each result with the carrier's own quote."
- H3 "What belongs on the pre-launch checklist?" Template F bullet list, genuinely list-shaped. Items (wording is Virtina recommendation, not sourced; sample size left to the team, no "5 to 10 orders" standard):
  - Every freight product has weight, length, width and height.
  - Each class was checked against the current NMFC after the latest docket.
  - Trigger rules are written down (minimum weight, freight-only products).
  - Carrier accounts are connected and tested with real credentials.
  - Accessorial options appear and reach the carrier request.
  - Backup behavior is chosen (fallback rate, quote request or block) and tested by forcing a failure.
  - A mixed parcel and freight cart is tested.
  - Block and classic checkout are both tested if your store offers both.
  - A sample of real shipments is rated in checkout, compared with the carrier's quote, then compared with the invoice after delivery.
  - The next docket review has a date on the calendar.
- H3 "How do you monitor quotes after launch?" Count backup-rate occurrences, review invoice adjustments against quotes, re-run the data check after each NMFC docket (next per ODFL: 2026-12-12 scheduled, as of 2026-11-26). Recommendations, labelled.
- Link: none new (ERP link already used in Q2).
- **Image 4 after this H2.**

### Q9. When should you bring in a developer? (id `when-to-hire-developer`)
- **Locked first sentence:** "Bring in a developer when freight rules need custom logic that apps and plugins do not cover."
- Triggers: several ship-from locations, ERP-owned weights and classes that must sync, custom pallet or packing logic, 3PL routing, or a rating flow that must differ by customer group. Labelled as Virtina's view.
- Factual next-step sentences allowed: Virtina handles custom plugin development, integrations and B2B builds (brand.md). **Never say Virtina has built, tested or measured LTL rating projects.**
- Link 9: `/order-fulfillment-services-ecommerce/`, anchor "order fulfillment services" (3PL and warehouse integration). Link 10: `/b2b-ecommerce-development/`, anchor "B2B eCommerce development".
- No contact link in the body (rule: internal links in body sections only, 10 is the ceiling). Conclusion has no link.

### People also ask (Template H), 3 questions, 2 to 3 sentence answers, no links
1. **What does LTL mean in ecommerce shipping?** Less-than-truckload: palletized freight that shares trailer space with other shippers' freight and does not need a whole truck. (Definitional. Human to confirm wording. Do not cite a carrier or broker page I only saw as a search summary.)
2. **What is an accessorial charge?** An extra charge for a service or condition added to the base freight rate, such as liftgate, residential or limited-access delivery (the three options listed in C3).
3. **What is a bill of lading?** The shipping document that describes the freight and travels with it. NMFTA advises recording exact dimensions on every one (C7).

### Conclusion (Template I), 2 short paragraphs, white text, NO links, no "in conclusion", no CTA button
Beats: start with data, test the whole flow, set a recheck date. Mention the upcoming 2026-12-12 docket as "scheduled per ODFL as of 2026-11-26" (drop or reword if publishing after that date). End with one plain sentence: if freight rules need custom logic, a developer review of the rating flow is the next step.

### FAQ (Template J), exactly 4, no links, answers 1 to 3 sentences, do not repeat body answers
1. **Do I need NMFC item numbers or only a freight class?** The two WooCommerce plugin listings checked ask for a freight class, and one says to take it from the NMFC directory (C3, C4). Ask your carrier whether it also wants item numbers on shipping paperwork.
2. **Can I add a markup to freight quotes?** One carrier-specific plugin listing checked on 2026-11-26 lists a markup option (C3). Confirm the setting in any tool you evaluate, and tell buyers when a handling fee is included.
3. **Do LTL freight plugins work with the WooCommerce block checkout?** One freight plugin listing checked says it works with block and classic checkout (C5). Test any plugin on the checkout type your store runs.
4. **What store data does a freight rating plugin send out?** One freight broker plugin listing says it sends cart and order data to an external server (C5). Read the data and privacy notes of any rating tool before you install it.

The FAQ is one block, mirrored exactly in FAQPage JSON-LD. Questions dropped for lack of a source: free shipping applying to LTL, negotiated-rate behavior, abandonment figures.

## 6. Claim-to-source register for the creator (allowed wording only)

| ID | Allowed use | Source (cited in plain text unless marked external link) | Dated | Confidence | Constraint |
|---|---|---|---|---|---|
| C1 | WooCommerce shipping classes group products and add class costs to methods such as flat rate. Do not say "Woo cannot rate LTL". | WooCommerce docs, product shipping classes | 2026-11-26 | High | Silence on LTL is an inference, say "the page covers flat-style costs only" |
| C2 | WooCommerce Shipping extension lists UPS, FedEx, USPS, DHL Express. No LTL carrier listed. | WooCommerce docs, Shipping and Tax | 2026-11-26 | Medium | Labels only, not checkout rating |
| C3 | One carrier-specific LTL plugin listing: needs carrier account and API keys, paid key after trial, per-product weight, dimensions, class, density estimate if no class, liftgate, residential, limited access, backup rates, markup, whole cart LTL if one item is LTL, invoice may differ from quote | WordPress.org plugin listing | 2026-11-26 | High for listing | Vendor listing, 20+ installs. No plugin name. Do not call it popular. |
| C4 | A second R+L-only plugin listing asks for API key, weight, dimensions, valid class, offers liftgate and inside delivery add-ons | WordPress.org plugin listing | 2026-11-03 modified | Medium | Illustration of "one carrier per plugin". No name. |
| C5 | A freight broker plugin listing: up to 4 delivery levels, block and classic checkout, no freight price means cart cannot finish checkout, own product spreadsheet, sends cart and order data to an external server | WordPress.org plugin listing | 2026-11-12 | High for listing | Under 10 installs. No name. |
| C6 | Per carrier ODFL: about 2,000 commodity items moved to density-based classes on 2025-07-19 | ODFL blog (EXTERNAL LINK 2) | 2026-11-26 | Medium-high | Attribute to ODFL, not NMFTA. Skip the tier-count detail. |
| C7 | NMFTA: ClassIT+ is the official digital NMFC, subscription needed, review commodities, update rating tools, coordinate with carriers, record exact dimensions on every bill of lading | NMFTA page (EXTERNAL LINK 1) | 2026-11-26 | High | Page has no dates or class specifics. Do not claim NMFTA dates. Do not claim the old item lookup is unsupported. |
| C8 | Dockets per ODFL: 2025-2 on 2025-12-06, 2026-1 on 2026-05-23, 2026-2 scheduled 2026-12-12, 2026-3 proposed for 2027-01-23 | ODFL blog | 2026-11-26 | Medium | Single carrier source. Recheck on publish day. |
| C9 | Density is weight divided by cubic feet, cubic feet is L x W x H in inches divided by 1,728 | ODFL blog | 2026-11-26 | High | Arithmetic only. No class table. |
| C10 | Shopify carrier-calculated shipping on Advanced and Plus. Grow can add it for an extra monthly fee or on annual billing | Shopify Help Center, enabling shipping carriers | 2026-11-26 | High | No dollar amount. Do not link. Recheck. |
| C11 | Shopify carrier service API: 10 s, 5 s, 3 s timeouts by request volume, no retry, backup rates on timeout or error, 15 min cache for successes, 30 s for errors | Shopify developer docs, CarrierService | 2026-11-26 | High | Shopify says it may change these. Check whether the page is flagged legacy. Do not link. |
| C12 | Shopify backup rates are fallbacks when rates fail or load slowly. A product with no weight counts as 0 | Shopify Help Center, backup rates | 2026-11-26 | High | Do not link. |
| C13 | ShipperHQ incident report: Shopify cut rate requests early from 2026-02-24 to 2026-03-12, no rates or backup rates, slowest carriers worst, fixed 2026-03-12 | ShipperHQ docs | 2026-11-26 | Medium-high | Vendor report, root cause stated by vendor. Attribute each sentence. No blame as fact. |
| C14 | Per ShipperHQ docs (2025-12-01): BigCommerce and Shopify do not natively support accessorial options at checkout, workaround is a carrier per accessorial | ShipperHQ docs | 2025-12-01 | Medium | May be out of date. Say "per ShipperHQ's documentation". |
| C15 | One rating tool (ShipperHQ docs, 2026-09-14): class per item (Magento 2 only), per shipping group or per box, highest class rates mixed shipment, LTL by minimum weight or freight-only products, other carriers hidden by default | ShipperHQ docs | 2026-09-14 | Medium-high | Frame as one tool. 150 lb is their example: do not use. |
| C16 | Rating tool marketing lists liftgate, residential, inside delivery, limited access | ShipperHQ marketing | 2026-11-26 | Low-medium | No carrier counts (page contradicts itself). Use only as "tools of this kind list these options". |
| C17 | Adobe Commerce out of box: UPS, USPS, FedEx, DHL. No LTL carrier listed | Adobe Experience League, carriers | 2026-11-26 | High | Not listed is not impossible. Do not link (platform-vendor domain, see section 0). |
| C18 | BigCommerce shipping providers: cache first, then Quote URL with items, origin, destination, lowest to highest, one carrier per app. Silent on timeout, fallback, plan limits | BigCommerce developer docs | 2026-11-26 | High for what it says | **Make no claim either way on timeouts, fallback or plan limits.** Do not link. |
| C21 | One BigCommerce agency documents a Freight option plus a checkout comment box for the buyer's freight company or a blank for a quote | Agency blog post | undated, 2026-11-26 | Medium | "One documented pattern". No name, no link, no 150 lb. |

**DROPPED:** C19 (Eniture class-error claim, never opened), C20 (FedEx 150 lb, secondary source only, carrier-primary check failed). Both stay out.

### DO NOT CLAIM (from research section 5, binding)
Any freight price, liftgate fee or accessorial dollar figure. "66% of shoppers expect free shipping". Any abandonment or conversion statistic tied to shipping cost or freight at checkout (Baymard's "48%" is banned, real figures are B2C). Anything on BigCommerce timeouts, fallback or plan limits. Shopify plan prices or the add-on fee amount. UPS or FedEx limits. NMFTA dates or class specifics NMFTA's page did not state. "The NMFC change broke your store." Plugin, carrier or broker names as recommendations, "best LTL plugin", "the standard". Any Virtina freight case, result, client, revenue or conversion figure. "Cannot" about a platform without "natively", the page and the date. Any ranking or "AI will cite this" promise. Any ChatSKU mention.

## 7. Semantic terms (10 to 15, natural prose, not stuffed)
LTL, less-than-truckload, freight class, NMFC, density, pallet, accessorial, liftgate, residential delivery, limited access, bill of lading, carrier-calculated shipping, backup rate, ship-from location, 3PL, request for quote, handling fee.

## 8. Internal-link ledger (10 links, body only, none in Summary, Introduction, Conclusion, PAA, FAQ)

All came from REST `status: publish` or opened pages in the research run. **None has passed the redirect-not-followed 200 check yet (B3).** Anchors are clean noun phrases of 2 to 5 words, no leading article, no "our", none repeated.

| # | Anchor | URL | Section | Purpose |
|---|---|---|---|---|
| 1 | ERP integration guide | https://virtina.com/ecommerce-erp-integration-netsuite-sap/ | Q2 | Where weights and classes should live (post 44225) |
| 2 | Shopify or BigCommerce wholesale | https://virtina.com/shopify-or-bigcommerce-for-wholesale/ | Q4 Shopify H3 | B2B plan context (post 43907). No table reuse. |
| 3 | Shopify development services | https://virtina.com/platforms/shopify-development-services/ | Q4 Shopify H3 | Custom rating logic is development work (page 10158) |
| 4 | WooCommerce development services | https://virtina.com/platforms/woocommerce-development-services/ | Q4 Woo H3 | Service page (`/platforms/` form only, the non-prefixed URL 301s) |
| 5 | Magento development services | https://virtina.com/platforms/magento-development-services/ | Q4 Adobe H3 | Service page (id 302) |
| 6 | BigCommerce development services | https://virtina.com/platforms/bigcommerce-development-services/ | Q4 BigCommerce H3 | Service page (id 10168, not re-fetched today) |
| 7 | WooCommerce checkout troubleshooting | https://virtina.com/woocommerce-checkout-not-working-fix/ | Q6 table row 6 | No shipping methods at all (post 44143) |
| 8 | WooCommerce B2B pricing setup | https://virtina.com/woocommerce-b2b-pricing-and-access-setup/ | Q7 | Quote request workflow (post 42393) |
| 9 | order fulfillment services | https://virtina.com/order-fulfillment-services-ecommerce/ | Q9 | 3PL and warehouse integration (page 37686) |
| 10 | B2B eCommerce development | https://virtina.com/b2b-ecommerce-development/ | Q9 | Service page |

Never use: `/contact/` (301), `/woocommerce-development-services/` (301), `/ecommerce-migration-services/` (404). No `/get-in-touch/` link this time because the body is at the 10-link ceiling and the Conclusion must stay link-free. Optional swap if the user wants a contact path: replace link 10 with `/get-in-touch/`.
Optional extra (not locked): `/b2b-ecommerce-development-guide-manufacturers/`, only if one other link is cut.
External (2 max, `target="_blank" rel="noopener noreferrer"`): (1) https://info.nmfta.org/2025-nmfc-changes (anchor "ClassIT+ guidance", Q3), (2) https://www.odfl.com/us/en/resources/freight-knowledge/odfl-blog/nmfc-class-changes (anchor "ODFL's class change summary", Q3 and the density formula reference may reuse plain text). Do not repeat an anchor. No platform or competitor domain.

## 9. Images (realistic documentary photos of a person in the exact situation of the section; no metaphor, no neon, no concept art, no stock cliché handshakes)

Quality floor (CLAUDE.md, wins over any lower figure): 2x export, JPEG q90+ (Virtina checklist asks q94, use q94), 4:4:4, never upscale, never resize to hit file size, inspect each at 100% before upload. Every `src` starts `https://virtina.com/wp-content/uploads/`. `featured_media` a real media ID. Featured must not duplicate a body image (the theme prints the featured image on top). No screen text except Image 3. No carrier or brand logos. No readable prices, rates or invented figures anywhere in any image.

| Slot | Displayed | Scene (exact situation) | Placement | Alt text (length checked by hand, recount by script) |
|---|---|---|---|---|
| Featured | 1340x512 (2.617:1, upload native crop at 1895 to 2000 px wide) | A warehouse manager beside a shrink-wrapped pallet at a loading dock, laptop open on a pallet or workbench showing a generic B2B checkout shipping step, no legible text | top of article | "Warehouse manager checking a shrink-wrapped pallet beside a laptop showing a B2B checkout shipping step for LTL freight orders" (126) |
| Body 1 | 860x452 (file about 1720x904) | A warehouse worker measuring the height of a wrapped pallet with a tape measure, clipboard or handheld scanner in hand, scale visible | after Q2 | "Warehouse worker measuring the height of a wrapped pallet with a tape measure to record dimensions for LTL freight rate quotes" (126) |
| Body 2 | 860x452 | An ecommerce manager at an office desk, laptop showing a settings screen (no legible text), a printed list of carrier accounts beside it | after Q4 | "Ecommerce manager at a desk comparing shipping app settings on a laptop with a printed list of carrier accounts for LTL freight" (127) |
| Body 3 | 860x452 | An operations lead frowning at a laptop checkout page with a red "No shipping rates available" message (short text, large, high contrast. If the generator garbles it, regenerate or angle the screen so the message is a plain red banner shape. Never invent a fake site name.) | after Q6 | "Operations lead frowning at a laptop checkout page showing a no shipping rates available message for a pallet order" (115) |
| Body 4 | 860x452 | A shipping coordinator at a dock office desk comparing a printed carrier invoice with a checkout quote on a laptop, pen in hand | after Q8 | "Shipping coordinator comparing a carrier invoice with a checkout freight quote at a dock office desk to test LTL rate accuracy" (126) |

Four body images are allowed only because the article targets 2,600 words or more (MUST-FOLLOW 3: up to 5 for pillar guides over 2,500). If the draft lands under 2,500, cut Body 2 first. Gaps between images are 2 sections each (Q2, Q4, Q6, Q8), matching Format B. Per the standing user rule, documentary photos of people, not the bright split-panel social style.

## 10. Metadata, schema, byline

- **SEO title (Yoast):** `LTL Freight Rates at Checkout for B2B Stores | Virtina` (54 chars, ends `| Virtina`).
- **Meta description (155 chars, hand count, recount by script, must be 150 to 160):** `Show LTL freight rates at checkout on WooCommerce, Shopify, BigCommerce or Adobe Commerce. See the data, plan limits, and checks that keep quotes accurate.`
- **Focus keyword:** LTL freight rates at checkout. In title, slug (`ltl-freight-rates`), H1, first 100 words (Summary), and one H2 (Q4 or Q7 may carry "LTL" and "freight").
- **Slug:** `ltl-freight-rates-heavy-orders`.
- **Author:** Gigi JK, WP user 9. No invented reviewer, no fake bio details. Bio block (Template K) uses the existing Virtina author bio text, copied from a live post, not newly written credentials.
- **Dates:** published date set at publish. Visible "Platform facts checked November 26, 2026" line. `dateModified` equals the last real revision.
- **Schema:** BlogPosting or Article (headline, author Gigi JK, datePublished, dateModified, image), BreadcrumbList, and FAQPage JSON-LD that mirrors the 4 visible FAQs word for word. No HowTo (not a dependable tactic, and the checklist is not a Google HowTo). No Product or Service schema. No ratings. FAQPage rich result eligibility is restricted by Google, so schema is for machine readability only, no promise of display.
- **Category and tags:** publisher must query `/wp-json/wp/v2/categories` and set an existing taxonomy category (candidates 79 WooCommerce, 99 Shopify, 338, 415; search for a B2B eCommerce category first). Past post 44098 went out Uncategorized: check before push.
- **Status:** draft only.

## 11. Voice and format reminders for the creator

Second person, partner not vendor, "ship" and "fix what's broken" are fine. Banned: delve, leverage, navigate, landscape, ecosystem, "it's important to note", "in conclusion", hype words, "reach out", "cheap", "solutions" as filler. No em dashes (all four forms), no semicolons, no exclamation marks. Active voice, sentences 20 words or fewer, paragraphs 3 sentences or fewer, bold for emphasis only, bullets only for the pre-launch checklist and genuinely parallel items (Template F, `#43627f` circles, 16px). Tables use Template N with full inline styles and a dated 14px caption. All 20+ H3s use descriptive question or phrase text, never "Overview". External links `target="_blank" rel="noopener noreferrer"`, internal links `style="outline: none;"` with no target. No promotional anchors ("our guide"). Labelled recommendations: write "Virtina's view:" or "We recommend" in prose, never in an anchor.

## 12. Headline direction

Declarative or question, no clickbait, no "ultimate guide". Locked H1 is option 1.
1. How do you show LTL freight rates at checkout on a B2B store? (locked)
2. LTL freight at checkout: how each platform gets rates to the cart (fallback, not used)
3. Why your B2B checkout shows the wrong freight cost (rejected: that is only Q6, and a different intent)

## 13. Must NOT do

- Mention ChatSKU, any competitor agency, or recommend a plugin, carrier, broker or rating service by name.
- State any price, fee amount, abandonment or conversion figure, or the FedEx 150 lb figure.
- Claim anything about BigCommerce timeouts, fallback or plan limits. Say the page checked is silent.
- Present the worked example as a real client or carrier rating. It is hypothetical and carries no class number, price or outcome.
- Blame Shopify for the early 2026 incident as fact. Attribute to ShipperHQ.
- Use the "13 tiers replacing 11, adding classes 50 and 55" detail.
- Write "cannot" about a platform without "natively", the doc page and the date.
- Use promotional interlinks, put links in the Summary, Introduction, Conclusion, PAA or FAQ, or exceed 2 external links.
- Repeat the Summary answer in the Introduction, a Key Takeaways block, or the FAQ.
- Promise rankings, snippets or AI citations.

## 14. Gate check at brief stage (manual section 17)

1. Claims supported or qualified: register built, banned items listed. PASS for brief, creator must keep wording.
2. External citations resolve: NMFTA and ODFL opened in research. Publisher recheck. PENDING (B3).
3. Internal links exist: REST-confirmed, redirect check pending. PENDING (B3).
4. Case studies verified: none used, hypothetical labelled. PASS.
5. Primary query answered early: Summary answers it in 4 sentences. PASS.
6. No stuffing or filler: FAQ is new questions only, Key Takeaways omitted. PASS.
7. Comparison fair, dated, scoped: same four criteria, "not documented" used for BigCommerce. PASS.
8. Technical instructions safe and version-aware: dated, "recheck" caveats, no config changes advised without testing. PASS.
9. Metadata, hierarchy, schema: specified here, to be verified at push. PENDING.
10. Brand claims, CTA, compliance: no Virtina freight claims, CTA is factual. Needs user approval. PENDING.

Status: **READY FOR DRAFTING. NOT READY FOR PUBLICATION** until B1 to B6 clear.

## 15. Open questions for the creator (the only calls left to the creator)

- Exact phrasing of the Introduction hook, within the beats in section 5.
- Wording of decision lines, as long as each is one sentence and starts "If".
- Which of the two H3s in Q7 gets the longer paragraph. Keep each under 300 words per H3-less stretch.

**Locked (do not change without the orchestrator):** thesis, H1, slug, SEO title, meta description, Format B, the 9 H2 texts and their first sentences, the 4-row table cells, the diagnostic table rows, the hypothetical's numbers, the 4 FAQ questions, the 3 PAA questions, link table and anchors, 2 externals, image placements and alt text, ban list.
