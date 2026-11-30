---
title: Brief, refresh of Virtina post 31492 (Magento 2 one-step checkout extensions, 2026)
client: virtina
date: 2026-11-05
topic: Full rewrite of "Top 20 Magento 2 One-step Checkout Extensions in 2023" into a 2026 decision guide
audience: B2B and B2C Magento merchants, ecommerce leaders, developers (Luma, Hyva and Adobe Commerce stores)
stage: brief
slug: magento-2-one-step-checkout-extensions
research: clients/virtina/output/research/magento-one-step-checkout-refresh-2026-11-05.md ; clients/virtina/output/research/magento-checkout-chrome-verification-2026-11-05.md
uniqueness_audit: clients/virtina/output/research/uniqueness-audit-magento-checkout-refresh-2026-11-05.md
---

# Brief: Magento 2 one-step checkout extensions in 2026

Post 31492 is LIVE (status publish, author 25, featured media 31506, category 85 Magento, focus keyword "magento 2 one-step checkout extensions"). This is an in-place refresh. The URL slug does not change.

## 1. Format choice (MUST-FOLLOW section 11)

- **Chosen: Format D, decision playbook.**
- **Reason:** the reader's real question is "do I need an extension at all, or is native or Hyva Checkout enough?", which is a sequence of decisions (native, Hyva Checkout, extension, custom build), with checklists at each step, and the shortlist table sits inside that decision.
- **Last-10 check:** the inventory file is stale (last_updated 2026-09-09), so the recent formats come from the orchestrator's list and the project memory notes: 43876 A, 43857 C, 43863 B, 43805 D, 43764 D, 43845 B, 43758 C, 43753 E. Counts across those 8 known posts: A 1, B 2, C 2, D 2, E 1. No format is at 3 or more.
- **Skipped:** Format C. The old post was a "Top 20" listicle, C is already at 2 of the recent posts, and the user wants a short list, not 20 opinion items. Format A is not used because 43876 (a sibling Magento post going live Nov 6) is A, and two Magento posts back to back in the same format would look templated.
- **Caution for the orchestrator:** D is at 2. The two posts not in my known list (43336 Halloween, 43266 mobile checkout) were not format-checked. If either is D, D reaches 3 and the rule would need a switch to Format A.

## 2. Thesis

> In 2026 a Magento 2 one-step checkout extension is the third thing to try, not the first: native 2.4.7 to 2.4.9 checkout and Hyva Checkout cover more than they did in 2023, so name the gap first, then buy an extension only for that gap.

## 3. Why this, why now, why Virtina

- **Why this angle:** every top-ranking page is written by a vendor or vendor-adjacent seller, with a thin table (price plus a subjective label). None maps the 2.4.7 to 2.4.9 native checkout changes, none prices Hyva Checkout, none carries a compat, Hyva stance and support-terms table with a checked date, and none raises the payment-page security rules (CSP and SRI) as a buying question. Only Mirasvit discusses the Hyva Luma fallback.
- **Why now:** the 2023 post is stale or wrong in several places (two unsourced stats, vendor percentages, a duplicated vendor under two headings, vendors that are dead or unverifiable). Magento 2.4.9 shipped May 12, 2026. Hyva Theme went free and open source on Nov 10, 2025. User strategy (2026-11-05) favors comparison and decision posts that AI answer engines can cite.
- **Why Virtina:** checkout fixes are a core Virtina play (brand.md themes 5 and 6), Magento is a certified-partner platform, and the honest independent frame ("based on vendor documentation, with your own staging test") is a differentiator over self-ranking vendors.

## 4. Audience

Magento 2 merchants and their ecommerce leads who already know Luma, extensions, staging and basic checkout vocabulary. They are asking: "Is my checkout losing orders because of its layout, and what is the cheapest safe fix?" They hate vendor pitches disguised as editorial and "it depends" with no rule. Technical terms (CSP, Magewire, GraphQL, PWA) may be used after a short gloss.

## 5. Format and length

- Format D, decision playbook with an answer-first summary.
- Target 3,000 to 3,500 words (pillar range), excluding table cell text and FAQ boilerplate. About 14 minutes.
- Standard 4b rules apply: max 3 sentences per paragraph, max 20 words per sentence, 6+ H3, answer first in every H2.

## 6. WordPress and metadata

| Field | Value |
|---|---|
| H1 | Magento 2 one-step checkout extensions in 2026: do you still need one? |
| Slug | `magento-2-one-step-checkout-extensions` (unchanged, do not alter) |
| Meta title | `Magento 2 One-Step Checkout Extensions 2026 | Virtina` (53 chars, ends ` | Virtina`) |
| Meta description | Do you still need a Magento 2 one-step checkout extension in 2026? Compare nine vendors from their own pages, plus when native or Hyva Checkout is enough. (154 chars; the creator must recount after any edit and stay at 150 to 160) |
| Focus keyword | magento 2 one-step checkout extensions (unchanged) |
| Author | Gigi JK, WP user id 9 (user instruction). The old post's author is 25. Set `author: 9` in the PUT. Use no invented name; the bio paragraph (Template K) must be written fresh, not copied from the 43876 draft sentence "is an eCommerce agency that works with B2B and B2C brands on platform moves..." (8-gram risk). |
| Category | 85 (Magento), keep. Tags: keep the old post's tags unless the publisher finds them off-topic. |
| Status | The post is currently `publish`. See publisher warnings in section 16. |
| Featured media | New upload (do not reuse 31506). Real media ID. |

## 7. Structure (final order, all body H2s are questions in light-blue boxes, Template D)

Required H2 ids go in the TOC. TOC is Template C (inline SVG arrows, link blue `#00a0e2`), placed after the Introduction. The 43876 draft HTML (`clients/virtina/output/drafts/leaving-magento-what-moves-breaks-2026-11-05.html`) is the structural reference for the "new design" (Summary box id `summary`, Introduction id `introduction`, TOC as an H3, PAA, teal Conclusion, FAQ after the Conclusion).

### Byline row
Author Gigi JK, category Magento, "Updated 5 November 2026".

### Summary (Template A, id `summary`), about 90 words
First two lines are the answer, verbatim in substance:
1. "Magento 2 one-step checkout extensions can still help, but check first whether native checkout or Hyva Checkout is enough."
2. "Native 2.4.7 to 2.4.9 checkout already ships wallet express paths and clearer errors; Hyva Checkout is a separate paid product for Hyva stores." (Rewrite without a semicolon: voice.md bans semicolons.)
Then one sentence on what the post gives: a shortlist of nine vendors compared from their own pages, a what-to-check list, and a stay-or-switch test. No percentages.

### Introduction (Template B, id `introduction`), about 160 words
- Say this replaces the 2023 list of 20, why it is now short (some vendors could not be verified, one vendor appeared under two names).
- Include the one-line source note: "This list is based on vendor documentation checked on 2026-11-05." No payment or sponsorship claim of any kind, positive or negative. No "we tested". Say that prices and versions change and that each cell is "as shown on the vendor's own page".
- No internal links in the Introduction.

### TOC (H3, Template C)

### H2-1 (id `do-you-still-need-an-extension`): Do you still need a one-step checkout extension in 2026? (about 380 words)
- Direct answer first: "Not always, because native checkout in Magento 2.4.7 to 2.4.9 already ships wallet express paths, coupons in wallets and clearer checkout errors."
- H3: What does native Magento checkout ship from 2.4.7 to 2.4.9? Sourced items (paraphrase, Adobe release notes, checked 2026-11-05, plain-text source mention only):
  - 2.4.7: Braintree express buttons at the top of checkout (PayPal, Pay Later, Apple Pay, Google Pay); informative checkout errors instead of returning the shopper to the shipping step; Subresource Integrity on payment pages by default; Content Security Policy in `restrict` mode on payment pages.
  - 2.4.8: wallet modals show shipping methods; wallet buttons on product page, mini-cart, cart and checkout; Terms and Conditions checkbox renders HTML; coupon field works for virtual products; guest persistent-cart and duplicate-order fixes.
  - 2.4.9: Google Pay express sheet accepts promo codes; Apple Pay supports coupons and works in Chrome and Firefox; release notes say Apple Pay and Google Pay work with third-party checkouts such as Hyva Checkout; new admin setting for guest and customer cart merge quantities.
  - Only the first 100,000 characters of each release note were read. Say "the release notes list", never "native has no gap".
- H3: What can an extension still add? Drawn from vendor feature lists, labelled as vendor-listed: a single-page layout, delivery date, address autocomplete (Mageplaza, Webkul list it), gift options, extra fields, layout choices. Say "vendors list" not "it works".
- One short sentence on native structure: the default Luma flow separates shipping and review and payments. **Creator/publisher must verify this against Adobe's own checkout documentation before publish** (not in the research). If it cannot be confirmed, drop the step count and say "a multi-section flow".
- Close the section with one internal link: anchor `Magento development services` to https://virtina.com/platforms/magento-development-services/ in a sentence about checkout changes that need code.

### H2-2 (id `when-native-or-hyva-checkout-is-enough`): When is native or Hyva Checkout enough? (about 520 words, includes IMAGE 1 and TABLE 1)
- Direct answer first: "Native checkout is enough when your gaps are wallets, coupons and error handling, and Hyva Checkout is enough when you already run a Hyva Themes frontend."
- H3: When is native checkout enough? Bulleted conditions (Template F, genuinely list-shaped): your drop-off happens before checkout, your needs are wallets and coupons that 2.4.8 and 2.4.9 now ship, you are on a release older than 2.4.7 and an upgrade is due anyway, a Hyva move is planned within the year.
- H3: When does Hyva Checkout make sense, and what does it cost? Per hyva.io, checked 2026-11-05: EUR 1000 one-off for one Magento installation, unlimited domains and store views, one year of support and updates included, then EUR 250 yearly from the second year. The page also shows a five-year bundle; say "read the order form for the exact terms" rather than interpreting it. Per its page it is only compatible with the Hyva Themes frontend, and B2B and Adobe Commerce specific features are not fully supported yet. Hyva Theme is free and open source from Nov 10 2025 per Hyva's own post (dated Nov 6 2025); Checkout stays proprietary and paid. Link 1 external: hyva.io/hyva-checkout.html; link 2 external: the Hyva free/open-source post. Internal link here: anchor `Hyva theme guide` to https://virtina.com/magento-2-hyva-theme-guide/.
  - **Do NOT state that Hyva Checkout runs on Luma stores.** The research found Hyva docs implying it can, while Hyva's product page says Hyva Themes frontend only. Use the product page wording and attribute it.
- H3: What happens if you run a Luma checkout extension on a Hyva theme? Per Hyva docs (plain text): Luma-based checkouts such as OneStepCheckout, Amasty and Mageplaza run through a fallback module that turns the Hyva frontend off on those routes and loads Luma assets, so styling work is needed and the Hyva docs recommend Hyva Checkout. IWD's page says its extension stays inactive when Hyva Checkout is detected.
- TABLE 1 (Template N, 4 rows x 4 columns): Situation | Start with | Cost shape | Main limit. Rows: Native checkout; Hyva Checkout; One-step extension; Custom build. Cost shape uses only sourced figures (Hyva EUR 1000 / EUR 250; extension prices live in H2-3's table; custom build "scoped per project", no number). Caption: "Virtina's view, based on vendor and Adobe documentation checked 2026-11-05."
- Headless: one sentence. One-step checkout extensions are Luma-checkout add-ons and do not apply to a headless storefront. No PWA Studio lifecycle claim (secondary source only).
- IMAGE 1 goes after the opening paragraph of this H2.

### H2-3 (id `which-extensions-are-worth-shortlisting`): Which one-step checkout extensions are worth shortlisting? (about 700 words plus TABLE 2, includes IMAGE 2)
- Direct answer first: "Nine extensions are worth shortlisting for a Luma store, and Mageplaza is the documentation-based top pick for a typical Open Source store."
- H3: How was this shortlist built? Criteria in a short paragraph: the vendor's own page was opened on 2026-11-05, it sold a current product, and it stated a specific supported Magento 2.4 release or was free. Every cell is "as shown on the vendor's own page, checked 2026-11-05". "Not published" where a page does not say. State plainly that these are documentation reads, not test results. Vendor sites are named in plain text in the table caption (no vendor links, see section 9).
- IMAGE 2 after this H3's paragraph, before TABLE 2.
- TABLE 2 (Template N, 9 rows x 5 columns): Extension | Price as shown | Compat as shown | Hyva stance | Support terms. Cell content is in section 8 (facts ledger). Caption: "Checked on each vendor's own page on 2026-11-05. Prices change by edition and licence. Confirm before you buy." Row order: Mageplaza, MageDelight, Swissup FireCheckout, Webkul, Aheadworks, Amasty, Magefan, IWD, Magebees.
- H3: Which extension fits which store? Short "Virtina's view" paragraphs, each labelled as judgement from documentation:
  - Typical Luma Open Source store: **Mageplaza** (top pick). Basis: its page states Magento 2.4.4 to 2.4.9, a Hyva compatibility statement, an edition ladder (Standard, Professional, Ultimate), and 1 year of support and updates with 2 or 3 years optional. Must say verbatim in substance: "This is a documentation-based pick, not a test result." Name the close alternative: Amasty states 2.4.9 and Hyva-ready via Luma Fallback Checkout, with 12 months of support.
  - Adobe Commerce or Cloud with clear edition pricing: **MageDelight** (separate Open Source, Adobe Commerce and Cloud prices on the page; always say which edition a price belongs to).
  - Multi-store or EU shops that want frequent releases: **Swissup FireCheckout** (changelog shows monthly-style releases through Oct 8, 2026, an EU consumer-rights module in 1.36.0).
  - Tight budget with developer help: **IWD free** (Luma and Blank themes only, no license key) and Webkul (3 months of support included).
  - Hyva stores: price Hyva Checkout before buying a Luma extension.
- H3: Which extensions were checked but left out of the table? One "also checked" line, neutral: MageWorx One Page Checkout Suite, OneStepCheckout (onestepcheckout.com) and MageTop were also checked on 2026-11-05. They are not tabled because their compatibility lines say only "2.4.x" or "CE/EE" without a specific 2.4 release. Check each vendor's page for current terms. No criticism, no price. Do not mention CMSmart, LandofCoder, MLX-STORE, Mage-World, Hungersoft or BSS Commerce by name. (BSS vendor page was not checked and the Marketplace listing lags; omit.)
- One internal link at the end: anchor `Magento extension development` to https://virtina.com/magento-extension-development/, in a sentence about the case where no extension fits.

### H2-4 (id `what-to-check-before-you-buy`): What should you check before you buy a checkout extension? (about 420 words, includes IMAGE 3)
- Direct answer first: "Check the stated Magento version, the edition price, the Hyva stance, the payment-page security behavior and the support term before you buy."
- H3: Which Magento version and edition does the page state? Bullets of what to look for. Internal link: anchor `Magento upgrade services` to https://virtina.com/magento-upgrade-services/ in a sentence that an extension limited to older releases forces an upgrade first.
- H3: Does it work with the payment-page security rules? Per Adobe's 2.4.7 notes (plain text): Subresource Integrity on payment pages by default and Content Security Policy in restrict mode on payment pages, which can block existing inline scripts and may need allowlist updates. Question for any vendor: "Does the extension run on the checkout and payment pages with CSP in restrict mode on 2.4.7 and later?" **Never claim any named vendor fails or passes this.** IMAGE 3 here.
- H3: Do wallets, coupons and fields survive the extension? Checklist: Apple Pay, Google Pay and PayPal paths still show; coupons apply; terms checkbox renders; address autocomplete works with your shipping rules.
- H3: What are the support and exit terms? Support length, renewal price, refund window, how to uninstall and roll back. Internal link: anchor `Magento 2 migration checklist` to https://virtina.com/magento-2-migration-checklist-cost/, in a sentence that auditing every extension is also a step in a larger move. This link must sit at least 150 words away from the upgrade-services link.

### H2-5 (id `stay-or-switch`): Should you stay on your current checkout or switch? (about 330 words)
- Direct answer first: "Stay if you cannot name the gap an extension would fix, and switch only when you can name the gap and prove the fix on staging."
- H3: A six-question stay-or-switch test (Virtina's view, labelled as judgement, not a result). Numbered list, each a yes/no: 1) Can you name the checkout step or field where shoppers stop, from your own analytics? 2) Is that gap one native 2.4.8 or 2.4.9 already closes? 3) Are you on a Hyva Themes frontend? 4) Does your page-1 vendor state your exact Magento release and edition? 5) Can you test it on staging with sandbox payments? 6) Can you remove it cleanly? Plain scoring rule: no to question 1 means stay; yes to 2 means upgrade native first; yes to 3 means price Hyva Checkout first; yes to 4, 5 and 6 means shortlist and trial.
- H3: What should a staging test cover? Short bullet list only (sandbox payment, wallets, coupon, guest and registered, mobile, a failed card, rollback). Framed as "what to test", never "what we found".
- H3 or closing paragraph: when the checkout is a symptom of a bigger platform problem, one internal link: anchor `Magento to WooCommerce migration` to https://virtina.com/leaving-magento-what-moves-breaks/ (post 43876, goes live Nov 6; **must return HTTP 200 before the PUT or drop this link**). Do not oversell leaving Magento.

### H2-6 (id `does-your-magento-version-change-the-answer`): Does your Magento version change the answer? (about 150 words, no H3 so it must stay under 200 words)
- Direct answer first: "Yes, because an extension must match your Magento release, and Adobe's lifecycle page sets which releases stay supported."
- One short paragraph with the Adobe lifecycle page values (plain-text source "Adobe's lifecycle policy page, last updated September 18, 2026"): 2.4.9 released May 12, 2026, standard support to May 31, 2029; 2.4.8 to May 31, 2028; 2.4.7 to May 31, 2027; 2.4.6 ended standard support on August 11, 2026. One clause that Adobe's release-notes pages show slightly different end dates for 2.4.7 and 2.4.8, so use the lifecycle page.
- **Do NOT state the August 31, 2027 extended-support date for Open Source.** Do not mention extended support at all.
- One internal link: anchor `Magento support cliff` to https://virtina.com/magento-version-support-cliff-2026/. Do not re-argue PCI, the four paths or cost.

### People also ask (Template H, id `people-also-ask`), 4 questions, 2 to 4 sentence answers
1. Does Magento 2 have a built-in one-step checkout? (answer from the verified native flow wording, see H2-1 caution)
2. Is Hyva Checkout the same as the Hyva theme? (No: Theme free and open source since Nov 10 2025 per Hyva; Checkout is a separate paid commercial product.) Internal link: anchor `Hyva theme for Magento` to https://virtina.com/hyva-theme-for-magento/.
3. Do one-step checkout extensions work on Magento 2.4.9? (Only if the vendor page states it; as read on 2026-11-05, Mageplaza, Amasty, Aheadworks, Swissup, IWD, Magefan and MageDelight state 2.4.9 or a range ending 2.4.9.x; Webkul's current version lists 2.4.8; Magebees' page note says 2.4.9. Re-check before buying.)
4. Can a one-step extension work on a headless Magento store? (They are Luma-checkout add-ons; do not apply to a headless storefront.)

### Conclusion (Template I, id `conclusion`, white text on `#00d5c0`), about 130 words
Two short paragraphs. Restate the sequence: name the gap, check native and Hyva Checkout, then shortlist and trial on staging. A soft close inviting a conversation using "contact" or "talk to us" (no "reach out"), no link in the conclusion, no vendor pitch, no stat.

### FAQ (Template J, id `faq`), 7 questions, after the Conclusion. H2 text "Frequently asked questions" (sentence case)
1. How much does a Magento 2 one-step checkout extension cost? (Paid entry prices on the pages ranged from $149 to $237 as shown, with IWD free; Adobe Commerce and Cloud editions are priced separately where the page splits them; Magebees shows INR 9,370; Amasty shows default tiles with no edition picked.)
2. Will a one-step checkout extension slow my store? (No vendor speed figure is quoted here; none could be verified; test with your own monitoring on staging.)
3. Is one-step checkout better than the native Magento checkout? (Not by default; name the gap first.)
4. Does Hyva Checkout cost more than an extension? (EUR 1000 including year one, then EUR 250 yearly from year two, per hyva.io checked 2026-11-05; different scope: it replaces the checkout on a Hyva Themes frontend.)
5. Can I use a Luma checkout extension on a Hyva theme? (Via the Luma fallback with styling work, per Hyva docs; or Hyva Checkout.)
6. What happens to my checkout extension when I upgrade Magento? (Re-check the vendor's compat line; run the staging test.) Internal link: anchor `Magento 2.4.6 end of support` to https://virtina.com/magento-2-4-6-end-of-support-upgrade-or-move/.
7. How do I test an extension before buying? (Short answer pointing to the staging list.)

### Author bio (Template K)
Fresh sentence. Must not reuse the 43876 bio wording and must not use the "builds on WooCommerce, Magento, BigCommerce and Shopify" platform-coverage sentence (memory: it trips the 8-gram gate).

## 8. Facts ledger (use only these; every vendor fact is "as shown on the vendor's own page, checked 2026-11-05")

| Vendor | Price as shown | Compat as shown | Hyva stance | Support terms | Source of check |
|---|---|---|---|---|---|
| Mageplaza One Step Checkout | From $199 (Standard; Professional and Ultimate also listed). Install +$50 listed, though a "free installation" badge also appears (on-page conflict, say so) | Magento 2.4.4 to 2.4.9; Community, Enterprise, Cloud; v4.4.2 | Hyva compatible; free compatibility with Hyva Checkout offered on request | 1 year support and updates by default, 2 or 3 years optional; 60-day money-back | WebFetch |
| MageDelight One Step Checkout | One-time, per edition: Open Source $179, Adobe Commerce $359, Cloud $459 (higher struck-through prices also shown). Support renewal $119/year | Open Source, Adobe Commerce, Cloud, 2.4.7.x to 2.4.9.x | Page says its extensions are "Hyva-ready" and offers a free compatibility request; this product is not in its listed Hyva-compatible category | 12 months free support and updates; lifetime source access; 30-day money-back | WebFetch |
| Swissup FireCheckout | Not published on firecheckout.net | Open Source and Adobe Commerce 2.4.0 to 2.4.9; changelog 1.36.1 on Oct 8, 2026, 1.36.0 on Sep 18, 2026 | Docs say compatible with Hyva Themes | 1 year free support and upgrades; one license covers five installs; free installation | WebFetch (site and docs) |
| Webkul One Step Checkout | $179 Open Source; +$179 for Adobe Commerce; Hyva support +$150; installation +$35.80 | v5.0.6 (July 17, 2026) lists Magento 2.4.8 and PHP 8.4; 2.4.9 not stated | Hyva support sold as a +$150 add-on | 3 months included; 6 months +$71.60; 1 year +$89.50; 30-day money-back | WebFetch |
| Aheadworks Smart One Step Checkout | $237.00 per year (subscription) | Open Source and Adobe Commerce 2.4.7 to 2.4.9; v2.9.6 released June 15, 2026 | "Fully compatible with Hyva Themes" (quote under 15 words); page says third-party compatibility is not guaranteed | Support period label shown, terms not readable beyond the yearly price: write "not published beyond the yearly subscription" | Chrome |
| Amasty One Step Checkout | Plan tiles with no edition picked (defaults): One Step Checkout $159, Pro $309 (annual licence), Premium $899. Renewal of updates and support $189 (Pro). Say these are default tiles and that price changes with the edition selector (Community, Enterprise, Cloud) | Header: 2.4.9, 2.4.8-p5, 2.4.7-p10, 2.4.6-p15, 2.4.5-p15; V 2.10.0, release date not shown | "Hyva-ready storefront (with Luma Fallback Checkout)" | Product updates and support for 12 months | Chrome |
| Magefan Better Checkout | $149 (60-day and 365-day options selectable) | Magento 2.3.0 to 2.4.9 (CE, EE, ECE, B2B); latest version 2.1.1, April 4, 2025 | Not mentioned | 365 days free updates and support; renewal at 50% of price | Chrome |
| IWD Checkout Suite | Free, no license key (Pro tier "coming soon") | Open Source and Adobe Commerce 2.4.7 to 2.4.9; PHP 8.2 to 8.5; Luma and Blank based themes only | Hyva-ready; stays inactive if Hyva Checkout is detected | Not published | WebFetch |
| Magebees One Page Checkout | INR 9,370 as shown for Enterprise and Cloud editions; Open Source price not shown separately; shown in rupees, so give no dollar figure | v1.3.14 (June 19, 2026); page note says compatible with 2.4.9; range 2.2.x to 2.4.x | Not mentioned | 1 year free support, lifetime updates, 60-day money-back | WebFetch |

Other sourced facts: Hyva Checkout EUR 1000 one-off incl. one year, EUR 250 yearly from year two (hyva.io, Chrome, 2026-11-05); Hyva Theme free and open source from Nov 10 2025 (Hyva post dated Nov 6 2025, Chrome); Adobe lifecycle dates (H2-6); 2.4.7, 2.4.8, 2.4.9 checkout items (H2-1).

Mixed-edition rule: never place an Open Source price beside an Adobe Commerce or Cloud price without the edition label in the same cell. Never give a USD number for Magebees. Never give an Amasty "Open Source price".

## 9. Links

- **Internal (10, all anchors unique, clean noun phrases, 2 to 5 words, no leading article or gerund, none in Summary, Introduction or Conclusion):** Magento development services; Hyva theme guide; Magento extension development; Magento upgrade services; Magento 2 migration checklist; Magento to WooCommerce migration; Magento support cliff; Hyva theme for Magento; Magento 2.4.6 end of support. That is 9; the tenth is optional. If 43876 is not live (HTTP 200, no redirect) at push time, drop that link and the count is 8, still within range. `magento-migration-services` is not used (it covers moves into Magento only, and no move into Magento is discussed).
- **Spacing:** no two anchors within 120 words of each other. Placement above keeps at least one H3 of text between any two.
- **External (exactly 2, `target="_blank" rel="noopener noreferrer"`):** https://hyva.io/hyva-checkout.html and https://www.hyva.io/blog/news/hyva-is-free-open-source.html. `qa_virtina_draft.py` treats `adobe.com` as a competitor domain and would fail an Adobe link, so the Adobe lifecycle page and release notes are named in plain text with their date only. Vendor product pages are named in plain text too (they are not on the QA competitor list, but the 2-external cap is spent on Hyva, and the vendor pages are the post's evidence base, so they are listed by domain name in the table caption).
- Verify each internal URL returns 200 with redirects off immediately before the PUT. No `/contact/`.

## 10. Must include

- The answer in the first two lines of the Summary.
- A date stamp "checked 2026-11-05" in the Introduction and the table caption.
- The line: "This list is based on vendor documentation checked on 2026-11-05."
- "Documentation-based pick, not a test result" next to the Mageplaza pick.
- "Virtina's view" label wherever the text is judgement.
- Semantic terms (10 to 15 naturally): one-step checkout, single-page checkout, guest checkout, Luma, Hyva Checkout, Magewire, Content Security Policy, Subresource Integrity, express checkout, Apple Pay, Google Pay, PayPal, Braintree, GraphQL, headless, Adobe Commerce, Magento Open Source, extension compatibility, PHP 8.4 and 8.5, staging, rollback, delivery date, address autocomplete.

## 11. Must NOT include

- ChatSKU in any form. No mention of any other Virtina brand.
- "We tested", "in our tests", "our screenshots", "we installed", any result, speed number, Core Web Vitals figure or conversion lift claimed as Virtina's.
- Any sponsorship or payment sentence, positive or negative ("no vendor paid" is not allowed because the user has not confirmed it).
- Any conversion, speed or abandonment percentage: no Forbes 43%, no Statista 17%, no vendor 30%, 35%, 40%, 65%, 70%, 75%, no Baymard figure of any kind.
- CMSmart, LandofCoder, MLX-STORE, Mage-World, Hungersoft, BSS Commerce.
- The August 31, 2027 date, or any extended-support statement for Open Source.
- A claim that Hyva Checkout runs on Luma, or any PWA Studio lifecycle claim.
- A claim that any named vendor passes or fails CSP, wallets or Hyva Checkout.
- The old post's wording, em dashes (all four forms), semicolons, exclamation marks, banned words (leverage, landscape, ecosystem, delve, navigate as a verb, game-changing, best-in-class, "in conclusion").
- Possessive links ("our guide to").
- A Virtina platform-coverage boilerplate sentence naming WooCommerce, Magento, BigCommerce and Shopify together.

## 12. Image plan (user rule 2026-11-05: every image shows the section's own content; no metaphors, no people, no logos, plain-text titles only, big legible short words)

Conflict note: CLAUDE.md asks for person-in-situation photos. The user's newer, more specific rule (this job) is screens and labels, no people, so follow the user's rule. CLAUDE.md quality floors still apply (JPEG q90+, 4:4:4, no upscaling, view at 100%).

Style line to prepend to every prompt: "Photorealistic documentary photograph, sharp focus, natural window light, no people, no hands, no logos or brand marks, flat generic website UI, all on-screen text spelled exactly as quoted, large clean sans-serif capitals, fully legible."

### Featured image (display 1309x500, ratio 2.618:1)
Prompt: "[style line] Wide panoramic banner, ratio about 2.6 to 1, a clean desk with two monitors side by side. The left monitor shows an online checkout page with a bold title DEFAULT at the top, a progress bar reading SHIPPING then PAYMENT, and a small form with a few collapsed sections. The right monitor shows a single long checkout page with a bold title ONE STEP at the top and every field visible on one page: EMAIL, NAME, ADDRESS, SHIPPING, PAYMENT, and a large PLACE ORDER button. Centered above both monitors, big plain text: MAGENTO 2 ONE-STEP CHECKOUT. Keep the bottom-right corner of the image calm: empty desk surface and soft blur, nothing in it. Keep all text at least 6 percent away from the left, right and top edges so a crop does not cut it."
Alt (134 chars): `Two Magento 2 checkout screens side by side, a multi-step DEFAULT checkout and a single-page ONE STEP checkout with all fields visible`
Resolution warning: MUST-FOLLOW wants a file of at least 1895x724 and CLAUDE.md wants 2x display (2618 wide). A ChatGPT image is typically 1536 or 1792 px wide, and upscaling is banned. Generate the widest output offered, crop to 2.618:1, and if the width is under 1895 px report it to the user instead of upscaling. Ask the user which rule wins before generating.

### Body image 1 (H2-2, 670x352 display, 1340x704 file, ratio 1.903:1)
Prompt: "[style line] Three laptop screens in a row on a desk, each showing a checkout page with a bold title above it. Left title NATIVE: a two-step page with tabs SHIPPING and PAYMENT and a small row labelled EXPRESS PAY. Middle title EXTENSION: one long single page with stacked fields and a button PLACE ORDER. Right title HYVA CHECKOUT: a compact clean checkout with a side box labelled SUMMARY. Landscape, ratio about 1.9 to 1."
Alt (122 chars): `Three checkout screens labelled NATIVE, EXTENSION and HYVA CHECKOUT showing how Magento 2 one-step checkout options differ`

### Body image 2 (H2-3, before TABLE 2)
Prompt: "[style line] A laptop on a desk showing a plain comparison table screen. Column headers in bold capitals: PRICE, COMPAT, HYVA, SUPPORT. Three rows labelled EXTENSION 1, EXTENSION 2, EXTENSION 3. Cells contain short question words only: WHICH EDITION?, WHICH 2.4.X?, YES / NO / FALLBACK, HOW MANY MONTHS?. Landscape, ratio about 1.9 to 1."
Alt (120 chars): `Comparison table screen with columns Price, Compat, Hyva and Support for checking Magento 2 one-step checkout extensions`
Do not put any real vendor name or real price on this image (vendor-agnostic).

### Body image 3 (H2-4, CSP point)
Prompt: "[style line] A laptop on a desk showing a checkout page. Where the payment form should be, a red banner reads SCRIPT BLOCKED, and under it the words PAYMENT FORM NOT LOADED. A narrow browser console strip at the bottom shows the line BLOCKED BY CSP. The rest of the page is a plain checkout with EMAIL and ADDRESS fields. Landscape, ratio about 1.9 to 1."
Alt (120 chars): `Magento 2 checkout page with a SCRIPT BLOCKED error and payment form missing, showing a content security policy conflict`

Image rules: body images identical dimensions, 4 unique media IDs, unique alt each 80 to 150 chars (counted above), all `src` start `https://virtina.com/wp-content/uploads/`, featured not repeated in body, `loading="lazy"` on body images, view each at 100% before upload. Before upload ask: could a reader tell which H2 this image belongs to without the caption? If not, regenerate. Offer the user 3 to 4 variants of the featured image.

## 13. Checks the creator must satisfy (run by the publisher before the PUT)

- Standards 4b: no paragraph with 4+ sentences, no sentence over 20 words, first sentence of every H2 answers its question, 6+ H3 (plan has 14), every H2 over 200 words has an H3, H3 text descriptive.
- Templates A to N exactly, H3 as `<h3 style="color:#43627f;font-size:22px;">`, bullets Template F, tables Template N with caption, TOC Template C.
- Zero em dashes (four forms), zero semicolons, zero exclamation marks, zero banned words.
- Banned numbers: grep the draft for `%` and reject any percentage tied to conversion, speed, abandonment or vendor claims; grep for `43`, `17%`, `Baymard`, `Forbes`, `Statista`, `30%`, `75%`, `ChatSKU`, `we tested`, `August 31`, `2027` (only the dates May 31, 2027 for 2.4.7 end of standard support are allowed; flag any other 2027).
- 8-gram plan: normalise draft prose (strip tags, `style` attributes, `<style>` blocks, lowercase, remove punctuation) and compare 8-word shingles against: 42582, 43110, 43418, 43876 (local draft HTML), 36652, 36702, and the OLD 31492 text (from `magento2-onestep-backup-2026-11-05.json`, `content.raw`). Fetch the live posts by REST with `context=edit` where no local file exists. Allowed overlaps only: TOC section labels, template boilerplate. Everything else is rewritten. High-risk spots: the Adobe dates paragraph (42582 and 43110 carry similar dates, so write them as a one-line list in a new shape), the Hyva description (36652, 36702), the extension audit wording (43418), the platform-sentence boilerplate, and any vendor feature description copied from the old post.
- Outside links: exactly 2 external and 9 to 10 internal; `target`/`rel` correct.

## 14. Headline direction

Declarative with a question hook, sentence case, includes "Magento 2 one-step checkout extensions" and "2026".

1. Magento 2 one-step checkout extensions in 2026: do you still need one? (chosen)
2. Magento 2 one-step checkout in 2026: extension, native or Hyva Checkout?
3. Magento 2 one-step checkout extensions: what to check before you buy in 2026

## 15. Open questions for the creator

- Wording of "Virtina's view" paragraphs (keep each to two sentences and mark it clearly).
- How to phrase the on-page conflicts (Mageplaza install fee badge; Amasty default tiles) in the fewest words.
- Whether to add a small fit-by-store bullet list or keep it in prose (prose preferred; bullets only for checklists).

## 16. Publisher and orchestrator warnings

1. **Post 31492 is live.** MUST-FOLLOW section 8 says status draft, but the post is already published. A PUT that keeps `status: publish` changes the live page immediately. Fetch live state first (memory: never blind-overwrite); keep the live status and ask the user before pushing, or stage the HTML in a draft file and push on their word.
2. **Thrive rendering.** The old post was built in Thrive Architect (heading ids `t-1682688277905`). Thrive renders from `_tve_updated_post` private meta, which REST cannot write, so a REST update of `post_content` may not change the live page until the post is opened and saved once in Thrive. Compare `content.rendered` with the live page after the push.
3. **Author.** Send `author: 9` (Gigi JK). Old author id is 25.
4. **Yoast.** Send `yoast_wpseo_title`, `yoast_wpseo_metadesc` in `meta` and verify with a `context=edit` GET. Existing values are the 2023 ones.
5. **43876 link** depends on the new Magento migration post being live (Nov 6). Verify, or drop the link.
6. **Old image 31506** stays in the media library but is not reused.
7. The inventory file is stale (2026-09-09). Update the entry for 31492 (title, date, excerpt, format D) after the push.
