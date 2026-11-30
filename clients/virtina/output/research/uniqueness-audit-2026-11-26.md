---
title: Uniqueness audit - tax-exempt B2B buyers at checkout
client: virtina
date: 2026-11-26
topic: Stopping sales tax for resale-certificate buyers at checkout (Shopify, WooCommerce, BigCommerce, Adobe Commerce)
audience: B2B eCommerce managers and owners
stage: research
slug: tax-exempt-b2b-buyers-checkout
---

# Uniqueness audit, 2026-11-26 (MUST-FOLLOW-RULES section 1)

## What this audit is built from, and what it is not

- Built from: `_live-titles-2026-11-26.txt` (300 most recent posts, read in full by this run), the researcher's same-day WebFetch checks of virtina.com REST (research file section 1), the stale inventory `published-posts-inventory.md` (last_updated 2026-09-09, grep for tax / exempt / resale / certificate), and a local grep of every file under `clients/virtina/output` for "tax exempt", "resale certificate" and "exemption certificate".
- NOT re-run in this pass: live `GET /wp-json/wp/v2/pages?per_page=100&status=publish` and `GET /wp-json/wp/v2/search?search=tax exempt` (this run has no fetch tool). The researcher ran `posts?search=` and `search?search=` for "tax exempt", "resale certificate", "exemption certificate", "sales tax" and fetched the near matches. The pages sweep result relies on that run. Open item U1 below asks the orchestrator to re-run both calls once, with slug and fetched H1 matching (never the stored title alone).

## Candidates evaluated

| # | Candidate | Verdict |
|---|---|---|
| 1 | How do you stop charging sales tax to tax-exempt B2B buyers at checkout? (cross-platform, resale certificates) | SELECTED |
| 2 | Will customers have to reset passwords after a migration? | Rejected by researcher: overlaps 43876, 43507, 43418 migration posts, unresearched |
| 3 | Why is my WooCommerce store charging the wrong sales tax at checkout? | Rejected by researcher: broad, overlaps 44143, 44145, page 37143, drifts into tax advice (judgment rejection, not a verified duplicate) |

## Near matches found (what each actually covers)

| ID | Type | Slug | What it covers on this topic | Overlap risk |
|---|---|---|---|---|
| 42393 | post, 2026-06-22 | `woocommerce-b2b-pricing-and-access-setup` | One H2 (~233 words): "How do you handle tax exemption certificates for B2B buyers in WooCommerce?" WooCommerce only. Says a plugin enforces the exemption flag but does not judge certificate validity, and that expiry needs a reminder. | Partial. New post must not reuse its sentences, and should link to it from the WooCommerce H3. |
| 40578 | post, 2025-11-25 | `b2b-on-existing-shopify-store` | Brief mention of resale certificates and company-location exemption on Shopify. | Low. Shopify only, shallow. |
| 37143 | PAGE | `tax-service-compliance-providers-for-ecommerce-businesses` | Provider roundup (Avalara, TaxCloud certificate management in one H4). Never mentions resale certificates. | Low. Link target, not a competitor for the angle. |
| 43876 | post, 2026-11-06 | `leaving-magento-what-moves-breaks` | One passing line: WooCommerce core tax guide does not cover tax-exempt customers, plan it separately. | Low, but the new Woo H3 must not repeat that sentence. |
| 9686, 11070, 9949 (and 9665 per researcher) | posts, 2018-2019 | `tax-extensions-for-ecommerce-stores`, `sales-tax-extensions-for-volusion-store`, `e-commerce-sales-tax-ruling-in-usa` | Tax extension lists and the Wayfair ruling. Different intent. | Low. |
| (draft only) | local draft, not live | `woocommerce-vs-shopify-b2b-wholesale-2026-06-24` | Draft/research has tax-exemption lines, including a quoted Shopify sentence ("Shopify doesn't collect or store certificates") that this run could not verify. It is NOT in the live titles file. | Do not reuse any claim from it. If it is ever published, re-run this audit. |

Pages and posts fetched by the researcher with NO tax-exemption content: 43907, 39962 (`bigcommerce-b2b-edition-setup-quick-wins`), 38078 (`adobe-commerce-b2b-features`), 42202 (`woocommerce-b2b-customer-portal`), 42108 (`woocommerce-erp-integration`), 44283 (LTL post).

## The five checks for the selected topic

Proposed title (H1): How do you stop charging sales tax to tax-exempt B2B buyers at checkout?
Proposed slug: `tax-exempt-b2b-buyers-checkout`
Primary keyword: tax-exempt B2B buyers at checkout (variant: resale certificate checkout)

### CHECK 1, title overlap: PASS
No title in the 300 live titles shares 3 consecutive content words with the H1. Closest: 11070 "Sales Tax Extensions For Volusion Store" (shares "sales tax", 2 words), 42297 "...WooCommerce B2B buyers leave without buying..." (shares "B2B buyers", 2 words). Neither reaches 3.

### CHECK 2, slug overlap: PASS ON SUBSTRING, FAILS THE LITERAL 2-WORD RULE (decision U2)
- Substring: `tax-exempt-b2b-buyers-checkout` is not a substring of any live slug, and no live slug is a substring of it. PASS.
- 2+ shared words: `b2b-ecommerce-checkout-best-practices` (32043) shares **b2b** and **checkout**, which is 2 words, so the literal rule says REJECT. All other live slugs share at most one word (`tax-extensions-for-ecommerce-stores` and `sales-tax-extensions-for-volusion-store` share "tax"; `woocommerce-checkout-not-working-fix` shares "checkout"; many share "b2b").
- Why I still report it as a usable slug: both shared words are generic site-wide tokens ("b2b" appears in 20+ live slugs, "checkout" in 5+), 32043 is a 2023 generic checkout-best-practices post with no tax content, and the distinguishing words ("tax-exempt", "buyers") are unique. The last brief (LTL) avoided the issue by dropping "b2b" and "checkout" from its slug.
- Needs a user decision: waive for this slug, or switch to the fallback `tax-exempt-wholesale-buyers` (shares only "wholesale" with `shopify-or-bigcommerce-for-wholesale`, one word, PASS on every reading). The brief keeps the user's locked slug and lists this as blocker B2.

### CHECK 3, primary keyword: PASS
No post or page owns "tax exempt B2B buyers at checkout" or "resale certificate checkout". 42393 owns the topic only as one H2, not as focus keyword (its slug is about pricing and access).

### CHECK 4, angle and thesis: PASS
Thesis: a tax-exempt buyer stops being taxed only when checkout can identify that buyer when it calculates tax, so the exemption is two jobs (verify the certificate, then make checkout recognize the account), and the diagnostic is an identity test. No Virtina post argues this or covers all four platforms side by side or the "exempt buyer still taxed" failure diagnosis. 42393 is a WooCommerce-only setup section. Phrasing guard applies (8-gram rule), especially against 42393 and the one line in 43876.

### CHECK 5, cluster saturation: PASS ON THE SUB-NICHE, BORDERLINE ON THE BROAD READING (decision U3)
- Broad reading ("ecommerce sales tax"): 9686, 11070, 9949, 9665 and page 37143 = 5, which touches the "5 or more" line. All are 2018-2019 tax-extension or Wayfair posts plus a provider roundup, none answers what a B2B reader asks here.
- The rule says "same general subject means posts a reader seeking info on topic X would already find". A reader seeking how to exempt a wholesale buyer would find: 42393 (one H2), 40578 (a mention), 37143 (providers). That is 3 and none answers the question, so PASS.
- B2B / WooCommerce cluster is saturated (6+ posts). Documented sub-niche: tax-exempt buyer mechanics across four platforms plus the failure diagnostic. Unclaimed.

### Phrasing guard (post-draft)
Run the 8-gram diff against 42393, 43876, 40578 and the whole live corpus before any PUT. Strip `<style>` and inline style before diffing (known false-positive source).

## Final result

Topic APPROVED: CHECK 1 PASS, CHECK 2 pass on substring and one-word overlaps but literal 2-word overlap with 32043 (b2b, checkout) needs a user waiver or the fallback slug, CHECK 3 PASS, CHECK 4 PASS, CHECK 5 PASS on the sub-niche.

## Open items

- U1 (orchestrator): re-run `GET /wp-json/wp/v2/pages?per_page=100&status=publish` (paginate) and `GET /wp-json/wp/v2/search?search=tax exempt&per_page=50` plus `search=resale certificate`, match on slug and fetched H1. Report any hit that is not in the table above.
- U2 (user): waive CHECK 2 for `tax-exempt-b2b-buyers-checkout`, or switch to `tax-exempt-wholesale-buyers`.
- U3 (user, low): confirm the narrow reading of CHECK 5.
- U4 (orchestrator): `competitor-analysis-2026-11-26.md` does not exist (MUST-FOLLOW 4c). Research section 5 holds the facts (2 fetched pages, 3 not assessed). Save it as the file, noting Uncap was 403 and 3 pages were title-only, or fetch more.
