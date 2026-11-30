---
title: "Find the right part by describing the problem: what symptom search needs and how to test it"
client: chatsku
date: 2026-11-30
topic: Symptom and application search for industrial parts (SEO task #7)
audience: Owners, sales managers and ecommerce managers at B2B distributors and manufacturers
stage: draft
slug: describe-the-problem-find-the-part
yoast_title: "Find the right part by describing the problem | ChatSKU"
yoast_metadesc: "Buyers type the problem, not the part number. What symptom search needs, what a catalog must hold, and how to test any search tool on your own catalog."
focus_keyphrase: "find the right part by describing the problem"
format: how-to / test guide
byline: ChatSKU Team
research: clients/chatsku/output/research/describe-the-problem-find-the-part-2026-11-30.md
sources_checked: 2026-11-30
status: DRAFT, human approval required (see section 17 self-check)
---

# Find the right part by describing the problem

*Sources checked 2026-11-30. Disclosure: ChatSKU makes an AI catalog assistant. This article says plainly what our own pages do and don't document.*

## Quick answer

Searching by symptom, like "pump losing pressure", is a diagnosis step, not a lookup. Your catalog says what a part is. The buyer says what's going wrong. So a good tool returns a short list of candidate parts, asks a narrowing question or two, and says so when nothing in your catalog fits. Test that on your own catalog with real buyer phrases before you trust any tool, ours included.

## Key takeaways

- **The data gap is real.** Baymard found issues with symptom queries on 37% of the ecommerce sites it tested. That's consumer-heavy data, and we found no industrial equivalent.
- **Your catalog probably lacks the words buyers use.** Adding "used for" and "signs it needs replacing" fields is the cheapest fix.
- **Honest beats confident.** A tool that offers three candidates and a question beats one that names a single wrong SKU.
- **Test with 20 real phrases** from your emails and call notes, plus a few items you don't stock.

## How do buyers search when they don't know the part?

They use one of four routes, and only the first is a straight lookup.

| What the buyer types | Route | What your catalog needs | What usually goes wrong |
|---|---|---|---|
| "ZB-375-500" | Part number | The exact number, plus variants and cross-references | Dashes, spaces, supplier prefixes |
| "stainless hinge, about 4 inch" | Spec | Attributes in searchable form | Units and shorthand don't match |
| "bracket for the XYZ motor" | Application or fit | Compatibility data | Fit isn't stored anywhere searchable |
| "pump losing pressure" | Symptom | Problem language, candidate parts, questions | Keyword matches one word and returns noise |

*The examples are illustrative, not real queries from a customer.*

Baymard, which benchmarks ecommerce search, treats symptom searches as their own query type. Its 2026 update lists issues on 37% of sites for symptoms, compared with 12% for exact-product queries, 43% for use case and 44% for compatibility (per its section headings). That's a general ecommerce benchmark of 170+ sites, not a B2B study. Source: [Baymard query types](https://baymard.com/blog/ecommerce-search-query-types), updated 2026-04-29.

Baymard's example symptoms are "oil leak" at an auto parts site. Sound familiar? It's the same shape as an industrial buyer typing what they see.

We looked for research on how industrial buyers search without a part number. We found vendor marketing and help pages, nothing independent. So we won't give you a percentage for how often it happens. Your own logs will.

The other failure patterns are in [why traditional B2B product search fails](https://chatsku.com/traditional-b2b-product-search-fails/), so we won't repeat that table.

## What does a symptom search need that a part search doesn't?

It needs a candidate list and a way to narrow it. One symptom usually has several possible causes, so one confident answer is often a wrong one. That's our reasoning, not a sourced finding.

It does line up with Baymard's advice for symptom queries: return the range of product types that address the problem, rather than a pile of partial keyword matches. Baymard also suggests mining search logs for the language shoppers use and linking buying guides from results.

In practice a good symptom flow does four things:

1. Reads the problem in the buyer's words.
2. Offers a short list of candidate parts from your catalog.
3. Asks for the missing detail, like the model, the fluid or the pressure.
4. Says so when nothing fits, and hands the buyer to a person.

Step 4 matters most when the part is safety-critical or the buyer can't describe the equipment. Keep a human in that loop.

## What does a real example look like?

One distributor has built something close. Parts Town, a foodservice equipment parts distributor, offers a tool called PartPredictor. Per Digital Commerce 360's May 2026 report, technicians can search by model number or by plain-language symptom, across 120 brands and 18,000+ equipment models ([Digital Commerce 360](https://www.digitalcommerce360.com/2026/05/15/parts-town-updates-partpredictor-with-new-ai-backed-features/), 2026-05-15).

The article also relays company-reported results, including higher conversion among PartPredictor users. Those numbers come from Parts Town, with no method or control group shown. Read them as what one distributor says it built, not as proof symptom search works for everyone. It's foodservice equipment, not pumps or fasteners.

## What does it look like on your catalog? (Hypothetical)

This is a made-up scene, not a customer story, and not a result from any tool.

Say a maintenance tech types "pump losing pressure" into your site at 6am. Your catalog has seal kits, impellers, check valves and strainers. None of the product descriptions say "losing pressure."

A keyword search finds nothing or something random. A better flow shows the four product types as candidates and asks: which pump model, and what fluid? It makes no claim about the actual cause. The tech, or your inside sales rep, still decides.

The part types here are placeholders. Which ones belong on a real pump's list is an engineering question for your product people, not something this article can answer.

## What can an AI catalog assistant do here, and what can't it?

Here's what ChatSKU's own page documents, and nothing more. It describes search by spec, by application (like compatibility with a specific motor), by part number, and by plain-language description. Results come only from products in your catalog. When there's no match, it says so and asks for an exact name or part number. Near matches are labeled, for example a 3.5" hinge offered for a 4" request. It doesn't invent products or specs ([ChatSKU AI product search](https://chatsku.com/ai-product-search/), checked 2026-11-30).

The same page shows two vendor tests: a part number missing its dash still matched, but a very short fragment didn't. Those are our own tests with no method published, so treat them as a hint, not a benchmark.

What the page doesn't describe is symptom search. So we're not claiming ChatSKU diagnoses a failure. If your descriptions contain problem language, like "worn seal" or "low pressure", retrieval might match on it. That's a hypothesis you can test, and the test below does that. For the mechanism, see [how AI product search works](https://chatsku.com/how-ai-product-search-works/).

## How do you get your catalog ready for problem-based questions?

Add the words buyers use. This is a recommendation, not a sourced finding.

- **Used for.** One plain sentence on the job the part does.
- **Signs it needs replacing.** The symptoms a buyer would describe.
- **Fits models.** The equipment it works with.
- **Cross-references.** Load them, because they only work if they're in your catalog. See [part number cross-reference](https://chatsku.com/part-number-cross-reference/).

Then keep listening. If you tag buyer questions weekly, add a "symptom" tag next to "fit or compatibility". The routine is in [buyer chat questions and catalog gaps](https://chatsku.com/buyer-chat-questions-catalog-gaps/). The idea of grouping buyers by the job they're doing, not just what they typed, is in [jobs to be done](https://chatsku.com/job-to-be-done/).

## How do you test any search tool on symptom queries?

You need 30 minutes and your own notes.

1. Collect 20 real phrases from sales emails, call notes and chat logs. Use the buyer's exact words, typos included.
2. Add five requests for things you don't stock.
3. Run all 25 on each tool, using a sample of your catalog.
4. For each, record the top results, whether it asked a follow-up, and what it said when nothing matched.
5. Have a sales rep mark each answer: would you send this to the buyer?

A pass is a sensible candidate list, a useful question, or an honest "no match". A fail is a confident wrong part. Keep the fails. They tell you which catalog fields to add. The two tests in the [AI product search explainer](https://chatsku.com/how-ai-product-search-works/) cover the no-match case. For who gets the most from this, see [who a catalog assistant is built for](https://chatsku.com/who-b2b-catalog-assistant-is-built-for/).

## Frequently asked questions

### Can you search for a replacement part by symptom?

Sometimes. It depends on whether the tool can connect problem language to your catalog. Test it, because we found no independent data for industrial catalogs.

### Why does site search return zero results for plain-language queries?

Keyword search matches strings, not meaning. If your descriptions don't contain the buyer's words, nothing matches. Adding problem language to product fields helps either way.

### Can AI recommend the right part for a problem like low pressure?

It can suggest candidates from your catalog. It shouldn't be treated as a diagnosis. Safety-critical or ambiguous cases need a person.

### What's the difference between searching by part number and by application?

A part number is an exact lookup. Application search starts from the equipment or job, and needs compatibility data in your catalog.

### Does ChatSKU do symptom search?

Our pages document spec, application, part-number and description search. They don't document symptom search, so we don't claim it. Test it on your own catalog in the [live demo](https://chatsku.com/demo/).

## Conclusion

Buyers describe problems, and most catalogs describe parts. Close that gap with better fields, an honest candidate list, and a test on your own phrases. If you want to see how an AI catalog assistant handles your catalog, [try ChatSKU free](https://chatsku.com/signup/) or [see the live demo](https://chatsku.com/demo/).

---

## Claim-to-source register

| # | Claim | Source | Checked | Confidence | Caveat |
|---|---|---|---|---|---|
| 1 | Symptom 37%, exact 12%, use case 43%, compatibility 44% of sites have issues | https://baymard.com/blog/ecommerce-search-query-types | upd 2026-04-29 | High | General ecommerce; section headings, body text differs on overall rate |
| 2 | Baymard failure patterns and recommendations (range of product types, mine logs, buying guides), paraphrased | same | same | High | Paraphrase |
| 3 | Parts Town PartPredictor: model number or plain-language symptom, 120 brands, 18,000+ models | https://www.digitalcommerce360.com/2026/05/15/parts-town-updates-partpredictor-with-new-ai-backed-features/ | 2026-05-15 | Medium | Trade press relaying company claims; results not quoted as numbers |
| 4 | No independent research on industrial symptom search found | research notes | 2026-11-30 | n/a | Absence of evidence in two searches |
| 5 | ChatSKU search: spec, application, part number, description; catalog-only; no-match message; labeled near matches; no invented specs | https://chatsku.com/ai-product-search/ | 2026-11-30 | High | Vendor's own page, disclosed |
| 6 | ChatSKU page does not describe symptom search | same | 2026-11-30 | High | |
| 7 | Dash-missing part number matched; very short fragment didn't | same | 2026-11-30 | Medium | Vendor test, no method |
| 8 | Cross-references only work if in the catalog | same; https://chatsku.com/part-number-cross-reference/ | 2026-11-30 | High | |
| 9 | Keyword search matches strings, not meaning | https://chatsku.com/how-ai-product-search-works/ | live | Medium | Author reasoning, per that post |

Labelled as reasoning or recommendation (not sourced): diagnosis vs lookup, candidate list plus narrowing, catalog fields to add, 25-item test, human handoff for safety-critical cases. Deliberately excluded: Baymard "48%", the $30,000/month illustration, unverified MSC/Parker/Verusen/Scube claims, all Parts Town numeric performance claims, any trial length.

## Internal-link ledger (chatsku.com only)

| Anchor | URL | Purpose |
|---|---|---|
| why traditional B2B product search fails | https://chatsku.com/traditional-b2b-product-search-fails/ | Other failure patterns |
| ChatSKU AI product search | https://chatsku.com/ai-product-search/ | Capability source |
| how AI product search works | https://chatsku.com/how-ai-product-search-works/ | Mechanism, two tests |
| part number cross-reference | https://chatsku.com/part-number-cross-reference/ | Cross-reference data |
| buyer chat questions and catalog gaps | https://chatsku.com/buyer-chat-questions-catalog-gaps/ | Symptom tag routine |
| jobs to be done | https://chatsku.com/job-to-be-done/ | Buyer-job framing |
| who a catalog assistant is built for | https://chatsku.com/who-b2b-catalog-assistant-is-built-for/ | Fit |
| live demo / try ChatSKU free | https://chatsku.com/demo/ , https://chatsku.com/signup/ | CTA |

Slugs come from the 2026-11-30 sitemap/fetch checks in the research file. /ai-product-search/ is a page, fetched OK.

## Schema and technical notes

Article (BlogPosting) plus FAQPage mirroring the 5 visible FAQs. Visible byline and "sources checked" date. No Product or HowTo schema. Images (1 featured, 2 body) to be sourced by the publisher.

## Section 17 self-check

- Gate 1: pass. Reasoning is labelled as such.
- Gate 2: external sources were fetched by the researcher. I did not re-fetch them. The Digital Commerce 360 page and Baymard page need a publish-day recheck.
- Gate 3: pass on listed slugs. why-b2b-customers-still-call checked for overlap and has no symptom content.
- Gate 4: no case studies. The pump scene is labelled hypothetical and its part types are placeholders.
- Gate 5: pass.
- Gate 6: pass.
- Gate 7: not a comparison. Not applicable.
- Gate 8: the test steps are safe. The article routes safety-critical cases to a person.
- Gate 9: Yoast title 56 chars, meta under 155. Needs a render check.
- Gate 10: ChatSKU claims limited to ai-product-search page. No trial length.

Blockers before publishing (NOT READY until cleared):
1. Human editorial approval.
2. Publish-day recheck of Baymard and Digital Commerce 360 pages.
3. Optional upgrade: a dated real symptom test of ChatSKU on a real catalog would let a future update claim more. Until then the article claims nothing on symptoms.
