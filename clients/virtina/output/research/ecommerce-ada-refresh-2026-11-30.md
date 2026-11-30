---
title: Research notes - refresh of eCommerce ADA compliance post (2026-11-30)
client: virtina
date: 2026-11-30
topic: Refresh https://virtina.com/ecommerce-ada-compliance/ with current evidence and platform-specific sections
audience: B2B and B2C ecommerce leaders on Shopify, BigCommerce, Magento/Adobe Commerce, WooCommerce
stage: research
slug: ecommerce-ada-refresh
---

Access date for every URL below: 2026-11-30. Legal topic: nothing here is legal advice, and the post must say so near the top, not only in the FAQ. Do not publish from this file. Human approval required.

## 0. Uniqueness / inventory check (required)

- `published-posts-inventory.md` (last_updated 2026-09-09) lists one ADA post: ID 11570, slug `ecommerce-and-ada-compliance-what-you-need-to-know-checklist-included`, dated 2019-04-05. The live URL is `/ecommerce-ada-compliance/` and the H1 now reads "eCommerce ADA Compliance in 2026...". So the slug in the inventory differs from the live slug. **Confirm the real WP post ID and whether the old slug 301s** before any REST update (GET `/wp-json/wp/v2/posts?slug=ecommerce-ada-compliance`). Do not create a second post.
- A refresh of an existing post is not a new-topic uniqueness case, so the five new-post checks do not apply. They DO apply to any NEW platform-specific posts (see section 8). Cluster check for those: only this one ADA post and the `/ada-wcag-accessibility-audit/` service page exist in the inventory/page grep. I did not run the `/wp-json/wp/v2/pages` and `/search` sweep (no Bash in this run). Run it before drafting new posts (pre-check 0).
- Related posts whose angles to avoid duplicating: none on accessibility in the inventory. Nearest: `/ecommerce-store-agent-ready/` (AI visibility) and the platform-comparison posts. Do not reuse their phrasing.
- The ADA audit service page (`/ada-wcag-accessibility-audit/`, loads fine, H1 "Find the barriers before a demand letter does") repeats the same four stats as the blog (5,000+ suits, about 70% ecommerce, 64% under $25M, $1M FTC order). Update both together so figures never disagree.

## 1. Live post audit (fetched 2026-11-30)

Title/H1: "eCommerce ADA Compliance in 2026: What Store Owners Need to Know (Checklist Included)". Header date shows **April 5, 2019**; no modified date shown.

Sections in order: Summary; Introduction (with H3 Table of Contents); Why are online stores being sued over accessibility?; What does the ADA require from an online store? (H3 What about the new DOJ rule?); Should you follow WCAG 2.1 or WCAG 2.2?; Do you need to comply if you sell to Europe?; Can an accessibility widget make your store compliant?; The 2026 eCommerce accessibility checklist (8 H3s: Navigation and keyboard access, Product images and media, Product pages, Cart/checkout/account, Colour/text/layout, Structure and content, Pop-ups and third-party tools, Policy and ongoing checks); How do you audit your store for accessibility?; People also ask (3 H3s); Conclusion; Frequently Asked Questions; Share this article.

Platform coverage today: WooCommerce, Shopify, BigCommerce, Magento are only named in passing. There is no platform-specific section. This is the gap the rising searches expose.

Existing external links (5): CDC adult disability release; UsableNet 2026 trends blog; Federal Register 2026-07663; EUR-Lex EAA summary; FTC accessiBe order. Internal: `/ada-wcag-accessibility-audit/` (relative link), `/ecommerce-website-redesign/`.

### Flags (outdated, unsourced, inconsistent)

| # | Live-post claim | Problem | Status after research |
|---|---|---|---|
| F1 | Publish date 2019, no modified date | Misleads readers and engines on freshness | Add visible "Last updated" date and reviewer line. Real changes only, no cosmetic date bump. |
| F2 | "More than 5,000 digital accessibility lawsuits in 2025", "nearly 70% ecommerce", "64% under $25M", "1,427 repeat" | Single tracker (UsableNet), includes state courts. Other trackers count differently | Verified against UsableNet (R1). Add Seyfarth and EcomBack and explain why counts differ (R2, R3). |
| F3 | "New York, Florida and California see the most filings" (no numbers) | Unsourced, and not accurate for federal court, where Illinois is third | Replace with figures (R2, R3). |
| F4 | "In 2019 the Supreme Court declined to hear Domino's appeal" | No case cite | Verified (R9). Add case name and what the denial does not mean. |
| F5 | "Courts expect WCAG 2.1 or 2.2 Level AA" | No case cited, overstated | Reword: there is no DOJ technical standard for private sites. WCAG AA is the common benchmark in settlements and orders (R8, R10). |
| F6 | "DOJ Title III rulemaking is now paused" | No link | Supported by Seyfarth/others (R7), but secondary. Reword with date. |
| F7 | Title II dates "April 2027 / April 2028" | Correct but loose | Make exact: April 26, 2027 and April 26, 2028 (R5, R6). |
| F8 | FAQ: FTC "fined" accessiBe | Imprecise | Say "ordered to pay $1 million" in a final order approved April 22, 2025 (R11). |
| F9 | Overlay lawsuits "often more than 100 a month" | Unsourced | UsableNet chart shows about 95 to 155 per month (R1, read from a chart, see caveat). Use that attribution or cut. |
| F10 | Automated tools "find roughly a third of real issues" | Unsourced | No source found in this run. Remove or find a primary source. |
| F11 | EAA microenterprise "under 10 employees and under EUR 2M" | No specific source; omits that it covers services, not products | Fix with Directive text (R12). |
| F12 | "reply within minutes" vs "within 24 hours" | Inconsistent CTA | Pick one the business confirms. |
| F13 | Author "Gigi JK" vs "Gigi J.K." | Inconsistent | Normalise. |
| F14 | Firm legal assertions ("Yes, if you sell to consumers in the EU") but disclaimer only in FAQ | Compliance gate 10 | Move a one-line "not legal advice" note near the top; soften to "generally". |
| F15 | 5 external links | MUST-FOLLOW-RULES section 6 caps external links at 2, and no competitor domains | Decision needed (see section 7). |
| F16 | Checklist items "tap targets 24x24", "contrast 4.5:1 and 3:1", "zoom 200%" have no link | WCAG facts, easy to source | Target size = SC 2.5.8 (R10). Contrast and 200% zoom are WCAG 1.4.3 and 1.4.4: cite W3C in text, not as a link if the cap is hit. |

## 2. Claim-to-source register

Confidence: H = primary/official fetched this run; M = reputable secondary or only seen in search snippet; L = vendor/unverified.

| ID | Claim | Source URL | Source date | Conf. | Caveat |
|---|---|---|---|---|---|
| R1 | More than 5,000 digital accessibility lawsuits filed in 2025; ecommerce nearly 70%; 64% of sued companies under $25M revenue (36% over); 1,427 suits against previously sued companies; 45% of federal cases involved repeat defendants; New York well over one-third of state-level suits; nearly 2,000 NY+CA state suits; federal "3,100-plus" | https://blog.usablenet.com/ada-web-lawsuit-trends-2026 | Published 2026-01-08; page updated Nov 2026 (modified 2026-11-25) | H | UsableNet sells accessibility services. It counts federal plus key state courts and its own method. Widget/overlay total is not stated; chart shows roughly 95 to 155 per month (my reading of a described chart). Re-fetch before publishing since page was updated Nov 2026. |
| R2 | 3,117 website accessibility suits in federal court in 2025, up 27% from 2,452 in 2024. Top federal states: New York 1,021; Florida 961; Illinois 585; Minnesota 162; Pennsylvania 137 | https://www.adatitleiii.com/2026/03/federal-court-website-accessibility-lawsuit-filings-bounce-back-in-2025/ | 2026-03-25 (Seyfarth Shaw) | H | Federal only. Does not break out ecommerce. Does not mention overlays. |
| R2b | 8,667 ADA Title III federal suits in 2025, 2% fewer than 2024; website suits = 36% (3,117 of 8,667); Seyfarth expects little change in 2026, some shift to state court | https://www.jdsupra.com/legalnews/ada-title-iii-federal-lawsuit-filings-2632226/ | 2026-02-12 (Seyfarth Shaw) | H for 8,667 and outlook; M for 36% (computed from R2 numbers, 3,117/8,667) | "28% in 2024" share and "California only 4 federal website suits" came from a search summary, not a page I read. Do not use without re-fetch. |
| R3 | EcomBack: 3,948 ADA website lawsuits in 2025, up 23.84% from 3,188 in 2024. By state: NY 1,108 (28.06%); FL 950 (24.06%); CA 787 (19.93%); IL 576 (14.59%); MN 160; PA 101; MO 85 | https://ecomback.com (report page) | Undated on page | H for numbers as shown on the page | EcomBack sells accessibility services. No ecommerce share or platform split on the page. Its widget counts conflict within the page (400+, about 600, about 900). Do not cite a widget figure from EcomBack. |
| R3b | EcomBack H1 2025: more than 2,000 suits, +37% | https://www.clym.io/blog/the-ada-deadline-small-businesses-dont-know-is-coming | 2026-04-02 | M | Secondary (Clym). |
| R3c | Shopify-hosted sites: 1,014 suits, 31.81% of platform-identified filings in 2024; 459 of 1,037 (about 44.3%) in Q1 2026 | via search results only (letstalkshop.com blog; clym.io) | n/a | L | NOT verified against EcomBack. Do not publish a platform share until read in the EcomBack report. No BigCommerce, Magento or WooCommerce shares found. |
| R4 | Why counts differ: Seyfarth 3,117 (federal website only), EcomBack 3,948, UsableNet 5,000+ (federal + state, digital incl. apps) | R1, R2, R3 | 2026 | H | Different scope and method. Never add them together. Present as a range with each tracker's scope. |
| R5 | DOJ interim final rule published 2026-04-20 (91 FR, doc 2026-07663): Title II compliance dates moved. Entities with population 50,000+: April 24, 2026 to April 26, 2027. Under 50,000 and special districts: April 26, 2027 to April 26, 2028. Effective April 20, 2026. Standard unchanged (WCAG 2.1 AA). Comments to June 22, 2026. | https://www.govinfo.gov/content/pkg/FR-2026-04-20/html/2026-07663.htm | 2026-04-20 | H | The live post links federalregister.gov, which edge-redirected (302 to an "unblock" page) when I fetched it. govinfo.gov loaded. Check the live link resolves for readers. |
| R5b | The rule covers Title II (state and local government) only; DOJ says Title III (28 CFR part 36) is not addressed. DOJ says generative AI "does not yet reliably automate the remediation" at scale. DOJ may propose changes to substance later. | same as R5 | 2026-04-20 | H | |
| R6 | ADA.gov restates: WCAG 2.1 AA required under the Title II rule; dates April 26, 2027 and April 26, 2028 | https://www.ada.gov/resources/web-rule-first-steps/ | undated | H | Page does not address private businesses. |
| R7 | DOJ Sept 22, 2025 Federal Register notice: plans a proposed rule to review 28 CFR parts 35 and 36, timing "To Be Determined"; DOJ plans to reconsider parts of the April 24, 2024 Title II rule to make them less costly | https://www.adatitleiii.com/2025/10/doj-to-re-examine-all-ada-title-ii-and-iii-regulations-on-a-tbd-timetable/ (summarising https://www.govinfo.gov/content/pkg/FR-2025-09-22/pdf/2025-18331.pdf) | 2025-10-23 / 2025-09-22 | M (law-firm summary of the FR notice; I did not open the FR PDF) | Open the FR PDF before quoting. The July 2025 "inactive list" move of the Title III web rulemaking appears only in a search summary, so treat as M-L. |
| R8 | No DOJ technical standard for private (Title III) websites; courts split on whether an online-only store is a "place of public accommodation". Ninth Circuit requires a nexus to a physical place; a California appeals court (2022) held ADA inapplicable to an ecommerce site with no physical store | https://www.troutman.com/insights/california-appeals-court-determines-ada-not-applicable-to-e-commerce-websites-lacking-a-brick-and-mortar-store/ and https://www.americanbar.org/groups/business_law/resources/business-law-today/2025-august/digital-accessibility-under-title-iii-ada/ | 2022-08-04; 2025-08 | M (seen in search results, not opened) | Open both before stating. Do not name the California case until read. State this as "courts disagree", never as "you are exempt". |
| R9 | Domino's Pizza v. Robles, No. 18-1539. Ninth Circuit ruled Jan 15, 2019. Supreme Court denied cert Oct 7, 2019. Denial has no opinion, so it is not a ruling on the merits | https://www.supremecourt.gov/docket/docketfiles/html/public/18-1539.html and https://www.scotusblog.com/cases/case-files/dominos-pizza-llc-v-robles/ | 2019-10-07 | H (docket seen in search results; consistent across 6 outlets) | Fetch the docket page once to confirm. |
| R10 | WCAG 2.2 became a W3C Recommendation 5 October 2023; 9 new success criteria; SC 2.5.8 Target Size (Minimum) AA = 24 by 24 CSS px; 2.0/2.1 criteria essentially unchanged except 4.1.1 Parsing removed | https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/ | 2023-10-05 | H | |
| R11 | FTC final order approved 2025-04-22 (3-0): accessiBe to pay $1 million; barred from claiming its automated tools make any website WCAG compliant without evidence; must disclose material connections to reviewers | https://www.ftc.gov/news-events/news/press-releases/2025/04/ftc-approves-final-order-requiring-accessibe-pay-1-million | 2025-04-22 | H | Do not say "fined". Do not name accessiBe as proof that all overlays fail. The order is about unsubstantiated claims. |
| R12 | EAA (Directive (EU) 2019/882): measures apply from 28 June 2025; e-commerce services in scope; Article 32 microenterprise exemption applies to services; penalties set by each Member State (Art. 30) | https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32019L0882 (headings only retrievable) and https://eur-lex.europa.eu/EN/legal-content/summary/accessibility-of-products-and-services.html (empty on fetch) | 2019 / applies 2025-06-28 | M | I could NOT retrieve the full Directive text. Microenterprise definition "fewer than 10 staff and turnover or balance sheet not over EUR 2M" is from secondary sources (CCPC Ireland guidance https://www.ccpc.ie/business/enforcement/accessibility/european-accessibility-act-guidelines-for-microenterprises/, eBay seller pages). Verify the Directive's Art. 3(20)/Art. 32 text before publishing. Non-EU seller reach and B2B exclusions: secondary only. Do not state EUR 500,000 fine figure (unverified). |
| R13 | Shopify: accessibility statement (last updated 2025-07-07) lists Checkout VPAT at WCAG 2.2 A/AA, Dawn theme v2.4.0 VPAT at WCAG 2.1 A/AA, Admin VPAT WCAG 2.1 A/AA; says merchants have complete control over their theme code; page does not mention third-party apps | https://www.shopify.com/accessibility | 2025-07-07 | H | Shopify's stated testing target is WCAG 2.2 AA, but VPATs show 2.1 for Dawn and Admin. Do not link (competitor-domain rule), attribute in text. |
| R13b | Shopify Help Center theme guidance: following the guidelines "doesn't guarantee" a fully accessible store; merchant checklist (contrast 4.5:1 / 3:1, sequential headings, alt text, visible focus, no autoplay); warns not to remove link styles or focus style when editing CSS; no mention of apps | https://help.shopify.com/manual/using-themes/change-the-layout/accessibility | undated | H | Attribute in text. |
| R13c | Shopify's own POV (Oct 22, 2025) calls accessibility lawsuits a problem for small businesses, supports "notice and cure" reform, offers little concrete compliance guidance | https://www.shopify.com/news/accessibility-lawsuits | 2025-10-22 | H | Advocacy piece, not legal guidance. |
| R14 | BigCommerce developer docs: "basic accessibility requirements BigCommerce would recommend for all themes"; map Cornerstone to WCAG 2.1; recommend Lighthouse or Chrome accessibility tools; point to App Marketplace "Site Tools"; no conformance claim; note CAPTCHA can block users; merchants add alt text in Page Builder | https://docs.bigcommerce.com/docs/storefront/stencil/themes/accessibility (also https://developer.bigcommerce.com/stencil-docs/accessibility/WCAG-compliance-levels) | undated | H for the theme-accessibility page; M for WCAG-levels page (search only) | No VPAT/ACR for Cornerstone found in this run. Absence in my search is not proof none exists, so write "I did not find" or leave it out. Third-party claims about Cornerstone levels conflict (A vs AA vs 2.2): vendor sources, do not use. |
| R15 | Adobe Commerce: Adobe's FAQ says "The responsibility for accessibility is with the partner/merchant"; Adobe improves accessibility each release; Luma can be extended; merchants can build accessibility modules or use Marketplace extensions; no WCAG version named | https://experienceleague.adobe.com/en/docs/commerce-knowledge-base/kb/faq/accessibility | undated | H | |
| R15b | Adobe Commerce Storefront ACR, November 2025: covers WCAG 2.0, 2.1, 2.2 A/AA (AAA not evaluated), Section 508, EN 301 549. Does Not Support: 1.3.1, 1.4.11, 4.1.3. Partially Supports incl. 2.1.1 keyboard (Product Details, Wishlist), 2.4.3 and 2.4.11 focus (modals, Cart), 2.4.7 (signed-in Checkout), 3.3.1/3.3.2 | https://www.adobe.com/trust/accessibility/conformance/adobe-commerce-storefront-2025-acr | 2025-11 | H | **Scope caveat:** this ACR is for "Adobe Commerce Storefront" (Adobe's newer storefront product). It is NOT proof about a Luma, Hyva or custom Magento theme. A search summary said it covers only WCAG 2.0 A/AA; the page itself lists 2.0/2.1/2.2. Trust the page. I did not read the separate Adobe Commerce 2021 ACR (https://www.adobe.com/trust/accessibility/conformance/adobe-commerce-2021-acr). Read it before writing about Luma. No Hyva accessibility documentation found. |
| R16 | Vendor commentary that Magento/BigCommerce/Shopify themes have gaps (missing skip links, unlabeled inputs, quick view, faceted search) | testparty.ai, audioeye.com, accessibilitychecker.org blogs (search results only) | 2025-2026 | L | Vendors selling audits. Use only as "what to test first", never as fact about a platform. Better: Virtina's own audit findings, if the business approves sharing them. |
| R17 | Overlays: FTC order (R11). Virtina service page states it fixes code instead of using widgets | https://virtina.com/ada-wcag-accessibility-audit/ | 2026-11-30 | H (first-party) | Keep post and service page aligned. |

## 3. Items I could not verify

- Full-year 2025 platform split of lawsuits (Shopify, BigCommerce, Magento, WooCommerce). Only secondary figures exist (R3c). The "rising searches by platform" intent is real but the data to say "Shopify stores are sued most" is not primary yet. Ask the SEO agent to open EcomBack's report in Chrome, or leave platform shares out.
- Ecommerce share from Seyfarth. Seyfarth does not report it. The "about 69% online retailers" figure in one search summary is unsourced here. Use UsableNet's "nearly 70%" with attribution.
- Full EAA Directive text (R12). Microenterprise exact wording, and whether a non-EU store is caught.
- WooCommerce: not researched in this run (task listed BigCommerce, Magento, Shopify). WooCommerce accessibility depends on the WordPress theme and plugins. Find the WooCommerce/WordPress accessibility-ready docs before adding a WooCommerce subsection.
- Actual Google PAA boxes. I could not pull live SERP PAA. The list in section 6 is drawn from the live post's own PAA/FAQ plus search-result question patterns. Mark as candidates and verify in Chrome.
- First-party Virtina audit findings per platform. None are in the repo that I read. Without approved client or audit data, platform "common gaps" must be sourced to vendor docs or labelled hypothetical.

## 4. Competitor / SERP scan (light)

I did not run a full ranking-page scan or word counts, so the MUST-FOLLOW-RULES section 4c file `competitor-analysis-{date}.md` does not exist for this refresh. The search results show the SERP is dominated by accessibility vendors (AudioEye, accessiBe, Reciteme, TestParty, BOIA, Adobe's own ADA guide) and law-firm blogs. Pattern: vendors blur "ADA compliance" with "buy our scanner" and often give per-platform advice without a legal caveat. Gap Virtina can own: platform-specific, source-dated, honest about what the platform vendor documents versus what the merchant owns. Run the 4c competitor file before publishing (blocking per checklist).

## 5. Platform summary (vendor-documented only)

| Platform | What the vendor documents (checked 2026-11-30) | Who owns the rest | Evidence gap |
|---|---|---|---|
| Shopify | Checkout VPAT WCAG 2.2 A/AA; Dawn v2.4.0 VPAT WCAG 2.1 A/AA; theme accessibility guidelines; developer best practices (R13, R13b) | Merchant controls theme code; any customised theme, section or app is outside the Dawn VPAT. Help Center says guidelines don't guarantee accessibility | Shopify's page says nothing about third-party apps. Dawn VPAT is version-specific (v2.4.0), so a store on a different theme or version is not covered |
| BigCommerce | Developer docs map Cornerstone to WCAG 2.1, recommend Lighthouse checks, list optional customisations (R14) | Developer and merchant; BigCommerce makes no conformance claim for themes | I found no ACR/VPAT for Cornerstone. Say "no conformance claim in the theme docs" (verifiable) rather than "no VPAT" (not proven) |
| Adobe Commerce / Magento | Adobe states responsibility sits with partner/merchant; Nov 2025 ACR for Adobe Commerce Storefront lists known failures (R15, R15b) | Merchant or implementation partner, including theme choice (Luma, Hyva, custom) and extensions | ACR scope is the Storefront product, not every theme. No Hyva a11y report found. 2021 Commerce ACR not read |
| WooCommerce | Not researched | Theme and plugin owners | Needs separate research |

Practical gaps to describe (each tied to a source or labelled hypothetical): customised themes drift from the vendor's tested baseline; third-party apps and widgets (reviews, quick view, chat, pop-ups, filters) are not covered by theme VPATs; checkout customisations; CAPTCHA (BigCommerce doc); focus and modal handling (Adobe ACR 2.4.3/2.4.11); form errors not tied to fields (Adobe ACR 3.3.1); status messages not announced (Adobe ACR 4.1.3).

## 6. People Also Ask candidates (to verify in live SERP)

1. Does the ADA apply to online stores? (answer: courts disagree, no DOJ web standard for private sites; litigation is active; see R8)
2. Is my Shopify store ADA compliant out of the box? (R13: no promise; merchant owns theme code and apps)
3. Is BigCommerce ADA compliant? (R14: theme docs map to WCAG 2.1, no conformance claim)
4. Is Magento / Adobe Commerce ADA compliant? (R15: responsibility with partner/merchant)
5. What WCAG level should an ecommerce store target? (AA; 2.1 for the government rule, 2.2 current W3C Rec)
6. Does the new DOJ rule apply to my private business? (No: Title II, state and local government only; R5b)
7. Does the European Accessibility Act apply to US stores? (If you sell to EU consumers, generally yes, subject to exemptions; verify Directive text)
8. Can an accessibility overlay or widget make me compliant? (R11, R17)
9. Do small stores get sued? (R1: 64% of sued companies under $25M revenue)
10. How much does an accessibility audit cost? **No sourced price in this run. Do not state a figure** unless the business gives a price range.
11. What happens if I get a demand letter? (Not legal advice: talk to a lawyer; do not ignore it. Virtina's service page offers technical response. Keep the post to the technical side.)

## 7. Exact edits to the live post

Writing rules for every edit: sentences 20 words or fewer; 3 sentences per paragraph max; no em dashes; first sentence of each H2 answers the heading; conversational voice; hypotheticals labelled.

E1. **Top of post.** Add under the byline: "Last updated: [publish date]. Reviewed by [name approved by the business]." Add one sentence: "This is general information, not legal advice. Talk to a lawyer about your own situation." Replace the 2019 publish date presentation per the site's author-block template; do not fake an earlier or later date. Needs human sign-off on the reviewer name (no fake bylines).

E2. **Summary and "Why are online stores being sued" H2.** Replace the single UsableNet block with a short comparison table (table is a real comparison, allowed):

| Tracker | What it counts | 2025 figure | Change |
|---|---|---|---|
| Seyfarth Shaw | Website accessibility suits in federal court | 3,117 | up 27% from 2,452 |
| EcomBack | ADA website suits, federal and state | 3,948 | up 23.84% from 3,188 |
| UsableNet | Digital accessibility suits, federal and state, incl. apps | more than 5,000 | not stated in the part I read |

Add one sentence after the table: "The counts differ because each tracker covers different courts and uses its own method, so don't add them up." Keep "nearly 70% targeted ecommerce", "64% under $25 million", and "1,427 against repeat defendants", attributed to UsableNet by name with year. Add: "In federal court, 45% of 2025 cases involved repeat defendants (UsableNet)."

E3. **Replace** "New York, Florida and California see the most filings" with: "In federal court in 2025, Seyfarth counted 1,021 website suits in New York, 961 in Florida and 585 in Illinois. EcomBack, which also counts state courts, put California at 787 and New York at 1,108." (R2, R3)

E4. **Domino's sentence.** Replace with: "In Robles v. Domino's, the Ninth Circuit held in January 2019 that the ADA reached the chain's website and app because they connected to its physical stores. The Supreme Court declined to hear the appeal in October 2019." Add: "That denial isn't a ruling on the merits, and courts still disagree about stores that have no physical location." Add the nexus caveat only after opening the R8 sources.

E5. **"Courts expect WCAG 2.1 or 2.2 AA."** Replace with: "No federal rule sets a technical standard for private websites. WCAG 2.1 or 2.2 Level AA is the benchmark most settlements, demand letters and audits use."  (Reword; do not claim courts "expect".)

E6. **H3 "What about the new DOJ rule?"** Replace body with exact facts: DOJ's 2024 rule applies to state and local governments (Title II) and requires WCAG 2.1 AA. On April 20, 2026 DOJ moved the dates: April 26, 2027 for entities of 50,000 or more people, April 26, 2028 for smaller ones and special districts. DOJ said the rule doesn't address Title III, the part that covers private businesses. Add: "In September 2025 DOJ also said it plans to review its Title II and Title III regulations, with no date set." What it means for a private store: no new deadline applies to you; lawsuits under Title III continue anyway. Keep the replaced Title III "paused" wording out unless R7 is opened and confirmed.

E7. **WCAG 2.1 vs 2.2 H2.** Add "WCAG 2.2 became a W3C Recommendation on 5 October 2023 and adds 9 success criteria." Add "Target Size (Minimum), SC 2.5.8, asks for 24 by 24 CSS pixels at Level AA." Keep the recommendation to build to 2.2 AA (it supersedes 2.1 criteria except 4.1.1 Parsing, which was removed).

E8. **EAA H2.** Replace the microenterprise sentence with a sourced version after reading Directive Art. 32: the exemption covers services provided by microenterprises, not products, and each EU country sets its own penalties. Add the date: the rules have applied since 28 June 2025. Say "if you sell to consumers in the EU, plan as if it applies" and "check the country where you sell". Remove any fine amount.

E9. **Widget H2 and FAQ.** Replace "fined" with: "In April 2025 the FTC approved a final order requiring accessiBe to pay $1 million over claims that its tool could make any website WCAG compliant." (Naming a company here is a factual, sourced regulatory action, not a competitor-agency comparison; confirm the brand team is fine naming it, otherwise say "an overlay vendor".) Replace "often more than 100 a month" with "UsableNet's 2025 chart shows roughly 95 to 155 suits a month against stores that had a widget", or cut it.

E10. **Remove** "They find roughly a third of real issues" unless a source is found (F10). Replace with "Automated scans catch only part of the problems. You still need keyboard and screen reader testing" (no number).

E11. **Checklist H3 "Pop-ups and third-party tools".** Add one line: theme VPATs and vendor conformance reports do not cover the apps you install. Source: Shopify's accessibility page doesn't address apps (R13); Adobe puts responsibility on the partner/merchant (R15).

E12. **New H2 after the widget section (see outline in section 8):** "Does your platform handle ADA compliance for you?"

E13. **People Also Ask block:** add 2 of the section 6 questions (platform out of the box; does DOJ rule apply to me). Keep 3-sentence limit. FAQ: do not repeat answers already in body; add only new questions (demand letter basics at technical level, audit cost only if a sourced range exists).

E14. **Links.** Current post has 5 external links; the rule allows 2. Recommended keep: Federal Register/govinfo (DOJ rule) and Seyfarth (adatitleiii.com) or UsableNet. Convert the rest to plain-text attribution with source name and date (CDC, FTC, EUR-Lex, UsableNet or Seyfarth). The user decides, since a legal post benefits from visible primary sources. Do not link shopify.com, bigcommerce.com or adobe.com (competitor-domain rule); attribute in text. Use the govinfo.gov URL for the DOJ rule: the federalregister.gov URL redirected to an "unblock" page for my fetch. Make the audit link absolute: `https://virtina.com/ada-wcag-accessibility-audit/` (loaded in this run; confirm 200 with redirects off before PUT). Add 5 to 10 internal links total; I have verified none besides the audit page and `/ecommerce-website-redesign/` (taken from the live post, not re-checked). Use [INTERNAL LINK NEEDED] for platform service pages until each is fetched and confirmed 200 (do not guess slugs; `/platforms/woocommerce-development-services/` and `/ecommerce-cart-migration/` are recorded as working in MUST-FOLLOW-RULES, section 6).

E15. **Metadata.** Title tag 60 chars max ending "| Virtina". Add "2026" and "Shopify, BigCommerce, Magento" only if it fits. Candidate (needs char count): "Ecommerce ADA Compliance 2026: What Stores Must Know | Virtina". Meta description 150 to 160 characters, mention lawsuit data, DOJ rule and platform guidance. Update Article schema `dateModified`. If FAQ schema stays, it must match visible FAQs exactly.

E16. **Tone fix.** Run the banned-word and em dash scan on the whole body (Virtina forbids em dashes in all four forms).

## 8. Proposed outline for the new platform section

Placement: new H2 after "Can an accessibility widget make your store compliant?" and before the checklist. Word budget: about 450 to 650 words plus one table. Format A refresh. Add the H2 to the TOC with an id. Each H2 section over 200 words needs at least one H3, so use these H3s (descriptive, not generic labels):

**H2: Does your ecommerce platform handle ADA compliance for you?**
First sentence (direct answer): "No major platform promises that your finished store will be ADA compliant, because your theme, apps and content change what shoppers actually get."

- Intro, 2 to 3 sentences: what vendors publish (conformance reports, theme guidelines), what they don't (your customisations).
- **H3: What does Shopify document for accessibility?** Checkout at WCAG 2.2 A/AA and Dawn v2.4.0 at 2.1 A/AA per Shopify's July 2025 statement; merchant controls theme code; Help Center says following guidelines doesn't guarantee accessibility. Common gap to test: customised sections and installed apps. Label as "what to test", not as a finding.
- **H3: What does BigCommerce document for Cornerstone and Stencil themes?** Developer docs map the theme to WCAG 2.1 and recommend Lighthouse checks, with no conformance claim. Gaps to test: CAPTCHA at login and checkout (BigCommerce's own doc flags it), customised mobile menu contrast.
- **H3: Who is responsible on Adobe Commerce and Magento?** Adobe's FAQ puts responsibility with the partner or merchant. Its November 2025 conformance report for Adobe Commerce Storefront lists non-support for info and relationships, non-text contrast and status messages, and partial keyboard, focus and form-error issues. Scope warning: it is the Storefront product, not every Luma, Hyva or custom theme.
- **H3: What does no platform cover for you?** Third-party apps, custom checkout changes, product images and alt text, PDFs/spec sheets (B2B: datasheets and price lists), pop-ups, and the content team's habits. Tie to the checklist H3s already in the post.
- **H3 or table: Platform comparison (dated 2026-11-30).** Columns: platform, what the vendor publishes, WCAG version named, who owns the rest, what to test first. Mark unknowns "not found" rather than guessing. Include a WooCommerce row only after it is researched.
- Optional short, labelled hypothetical (Section 11 of the master manual): "Hypothetical example: a store on a stock theme adds a quick-view app. The theme's report doesn't cover the app's modal, so keyboard users get stuck. Test it with the Tab key." Label it clearly as hypothetical, not a client case.
- Close with a one-line contextual CTA to the audit page, anchor as a clean noun phrase, for example "ADA and WCAG accessibility audit" (no "our", no leading article).

Longer term (not for this refresh): consider separate posts per platform ("Shopify ADA compliance", "BigCommerce ADA compliance", "Magento/Adobe Commerce ADA compliance") only after (a) the pages/search sweep, (b) the five uniqueness checks against this refreshed post (title, slug, keyword and angle will overlap with it unless they are tightly scoped to one platform's documented gaps), and (c) first-party audit evidence exists. Otherwise the platform section inside the refresh is the safer way to avoid cannibalisation.

## 9. Semantic terms to cover (10 to 15)

Title III, place of public accommodation, WCAG 2.2 Level AA, success criteria, VPAT / Accessibility Conformance Report (ACR), accessibility overlay, screen reader, keyboard navigation, focus indicator, color contrast, alt text, demand letter, remediation, conformance statement, Title II, European Accessibility Act, Section 508.

## 10. Gate status (master manual section 17) for the refresh as of now

- Gate 1 (claims supported): not yet. Open items: R7 (FR PDF), R8 (court sources), R12 (Directive text), F10, F9.
- Gate 2 (citations resolve): not yet. Re-fetch UsableNet (updated Nov 2026) and the federalregister.gov link.
- Gate 3 (internal links exist): not yet verified except audit page.
- Gate 4 (case studies): none used. Do not add a "client case" without approval.
- Gate 7 (comparisons dated and scoped): table must carry "checked 2026-11-30".
- Gate 10 (compliance): needs approved reviewer name, legal-advice disclaimer near the top, and approved decision on naming accessiBe.
- Result: **NOT READY FOR PUBLICATION** until the open verifications above are cleared and the competitor-analysis file (rule 4c) exists. This note is research only. Nothing was edited or published.
