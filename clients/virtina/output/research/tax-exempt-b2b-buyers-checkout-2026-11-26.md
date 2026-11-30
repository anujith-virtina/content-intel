---
title: Research notes - How do you stop charging sales tax to wholesale buyers with a resale certificate?
client: virtina
date: 2026-11-26
topic: Tax-exempt B2B buyers at checkout (resale certificates) on WooCommerce, Shopify, BigCommerce, Adobe Commerce
audience: B2B eCommerce managers and store owners (manufacturers, distributors, wholesalers) plus B2C founders adding a wholesale channel
stage: research
slug: tax-exempt-b2b-buyers-checkout
---

Reads done first: master manual, conversational-voice.md, MUST-FOLLOW-RULES.md, brand/voice/audience, published-posts-inventory.md (stale, last_updated 2026-09-09, so the live-titles file and REST searches were used instead). No ChatSKU mention anywhere. No legal or tax advice is given in the planned post; it covers platform mechanics and points to the state revenue department.

## 1. Topic selection

### Three candidates (typed the way a store owner would)

1. "How do I stop charging sales tax to wholesale customers with a resale certificate?" (Shopify / WooCommerce / BigCommerce / Adobe Commerce)
2. "Will my customers have to reset their passwords after I migrate my store?"
3. "Why is my WooCommerce store charging the wrong sales tax at checkout?"

### Pick: candidate 1

Why: strongest B2B fit (Virtina's core: wholesale pricing, company accounts, customer groups), a problem-shaped question, clear documented platform differences, real forum pain, and a verified gap in Virtina's corpus.

### Uniqueness checks run 2026-11-26 (WebFetch against virtina.com REST)

- Not in `_live-titles-2026-11-26.txt` (300 most recent). No title or slug with tax / exempt / resale.
- `posts?search=tax exempt`, `resale certificate`, `sales tax`, `customer passwords`; `search?search=tax exempt` and `exemption certificate` (posts and pages). Near matches fetched and read:
  - 42393 `woocommerce-b2b-pricing-and-access-setup`: one H2 "How do you handle tax exemption certificates for B2B buyers in WooCommerce?" ~233 words, WooCommerce only, needs TaxJar/Avalara/B2BKing, no guest/email/draft-order/block checkout issues. Partial overlap; the new post must not repeat its phrasing and should link to it.
  - 40578 `b2b-on-existing-shopify-store`: brief mention of resale certificates and "Company Location" exemption on Shopify Plus. Shopify only, shallow.
  - 37143 page `tax-service-compliance-providers-for-ecommerce-businesses`: provider roundup (Avalara/TaxCloud certificate management in one H4). Never mentions resale certificates. CTA/link target, not a competitor for this angle.
  - 9686 `tax-extensions-for-ecommerce-stores` (2018 era), 11070 Volusion sales tax extensions, 9949/9665 Wayfair posts: old, different intent.
  - 43876 / 43507 / 43418 migration posts surfaced for "customer passwords"; they cover migration generally, so candidate 2 was NOT cleanly verified as open and was rejected for that reason (and because password behavior is plan/app specific and I did not research it).
- Fetched and found NO tax-exemption content: 42393 aside, `shopify-or-bigcommerce-for-wholesale` (43907), `bigcommerce-b2b-edition-setup-quick-wins`, `adobe-commerce-b2b-features` (38078), `woocommerce-b2b-customer-portal`, `woocommerce-erp-integration`, the 2026-11-26 LTL post.
- Excluded recents: LTL freight (today), payment declined, order emails, backorders, quick order form, standing orders, outgrow platform, redesign vs rebuild, B2B marketplaces, migrations.
- Verdict for the five MUST-FOLLOW checks (analyzer to re-confirm title/slug once chosen): Check 1/2 pass (no overlapping words in titles/slugs; avoid slug words `woocommerce-b2b-...` combos already used); Check 3 pass (no post owns the keyword; 42393 owns only a section); Check 4 pass if thesis stays cross-platform and workflow/failure-mode focused; Check 5: B2B/WooCommerce cluster is saturated (6+ posts), sub-niche (tax-exempt buyer mechanics) is unclaimed. Save the formal `uniqueness-audit-2026-11-26.md` at the brief stage.

### Rejected candidates

- Candidate 2 (passwords after migration): overlaps the migration "what moves, what breaks" posts; unresearched; migrations are on the avoid list.
- Candidate 3 (wrong sales tax at checkout): very broad, overlaps checkout-not-working (44143), plugin conflict (44145) and the tax-provider page 37143; tax rate accuracy leans toward tax-advice territory. Not searched on the live corpus beyond "sales tax" (which showed no direct post), so this was a judgment rejection, not a verified duplicate.

## 2. Search intent and audience

- Primary intent: troubleshooting plus how-to ("how do I... / why is tax still charged to my exempt buyer").
- Reader: eCommerce manager or owner at a wholesale/distribution/manufacturing company (or a DTC brand adding wholesale) who already has buyers with resale certificates and is invoicing around tax manually or finding exempt buyers still taxed.
- Suggested format for the analyzer: Format D (decision/playbook by platform) or A (diagnostic). Check recency of formats in the last 10 posts before choosing.
- Stage: late consideration to implementation. CTA: B2B development service page and `/get-in-touch/`.

## 3. Claim-to-source register

Checked 2026-11-26 via WebFetch of the page text (WebFetch summarizes pages; wording below is paraphrase unless in quotes, all quotes under 15 words). "No date on page" means the page shows no date.

| # | Claim | URL | Source date | Supporting wording | Confidence | Caveat |
|---|---|---|---|---|---|---|
| 1 | Shopify customers can be set to Collect tax / Don't collect tax / Collect tax unless exemptions apply, via Customers > customer > Manage tax settings | https://help.shopify.com/en/manual/taxes/tax-overrides | No date on page | Three options listed; choose exemptions from a "Select exemptions" dropdown | High | Page also covers overrides; UI labels can change |
| 2 | Exempt Shopify customers must check out with the same email as their customer account | same | No date on page | "These customers need to check out using the same email address as the one listed on their customer account." | High | Page does not state a login requirement; a 2022 community answer says the customer must log in (see #20) |
| 3 | Customer exemptions take precedence over tax overrides (product and shipping) | same | No date | Page says customer exemptions take precedence | High | |
| 4 | Company location tax exemptions exist on plans that support Shopify B2B | same | No date | "Company location tax exemptions are available on plans that support Shopify B2B." | High | Plan names not listed on this page; see #6 |
| 5 | Shopify company: tax IDs and exemptions are per location and edited from the location page (Manage tax settings) | https://help.shopify.com/en/manual/b2b/companies | No date | "is location-specific and must be updated from the company location page" | High | Doc does not name plans |
| 6 | Core Shopify B2B (companies, locations, net terms) is on Basic, Grow, Advanced and Plus since April 2, 2026; direct catalogs to companies, unlimited catalogs, partial payments, deposits stay Plus-only | https://changelog.shopify.com/posts/key-b2b-features-now-available-on-non-plus-plans and https://help.shopify.com/en/manual/b2b/getting-started/plan-features | 2026-04-02 (changelog); help page no date | Changelog lists Basic/Grow/Advanced vs Plus-only features; plan table matches | High | Neither page mentions tax exemptions. Inference: location exemptions follow "plans that support B2B", i.e. all four plans since April 2026. Label as inference |
| 7 | Shopify added "Don't collect tax" at company-location level for B2B on 2024-09-05 | https://changelog.shopify.com/posts/don-t-collect-tax-option-now-available-for-b2b | 2024-09-05 | Option simplifies exemptions where no predefined exemption exists | High | Changelog does not state plan scope |
| 8 | If a customer has both customer and company-location exemptions, the location's take precedence | https://shopify.dev/docs/apps/build/tax/tax-exemptions | No date | Surfaced in search result summary, page not fetched in full | Medium | Fetch before citing |
| 9 | BigCommerce basic tax: make a tax-exempt customer group, exclude it in tax zones ("Only customers in these groups" for all other groups), add a 0% zone if Default Zone rate is above 0% | https://support.bigcommerce.com/articles/en_US/Public/How-do-I-have-customers-with-a-tax-exempt-status | No date on page | Steps 1-5 as fetched | High | Page says customer groups need Growth plan or higher; BigCommerce plan names change, re-check at drafting |
| 10 | BigCommerce with an automatic tax provider: set "Tax exempt code" on the customer record (Customers > View) | same | No date | "Tax exempt code" field; valid codes come from Avalara/TaxJar matrices | High | Provider-specific |
| 11 | BigCommerce says it cannot give tax advice; check with a tax professional | same | No date | Stated in the article | High | |
| 12 | BigCommerce control panel limits tax-zone group selection when a store has more than 1,000 customer groups (use Tax Zones API) | same | No date | Described in article | High | Edge case, likely cut |
| 13 | Adobe Commerce: tax = customer tax class x product tax class x tax rate, with customer classes assigned to customer groups; docs give a wholesale class example | https://experienceleague.adobe.com/en/docs/commerce-admin/stores-sales/site-store/taxes/tax-class and .../tax-rules | Last updated 2026-10-27 | "You can associate members of the Wholesale Customer group with the Wholesale tax class." | High | Adobe docs do not mention tax-exempt customers, zero-rate or excluding a class; do not claim a native "tax exempt" switch. Zero-rate approach is practitioner inference: flag [unverified] |
| 14 | Adobe Commerce certificate handling in practice comes from extensions (Avalara AvaTax listing on Commerce Marketplace; a certificate-sharing module for B2B companies/groups) | https://commercemarketplace.adobe.com/avalara-avatax-magento.html | Listing, no date; labelled 2.4.8-p3 | Listing says admins can upload and manage US/Canada certificates | Medium | Vendor marketing; Vertex doc found was archived v2.3 only (https://commerce-docs.github.io/merchdocs-archive/user-guide/v2.3/tax/vertex-setup-customer-exceptions.html), may not match 2.4.x |
| 15 | WooCommerce core tax setup covers tax classes but the setup doc does not cover customer or role exemptions | https://woocommerce.com/document/setting-up-taxes-in-woocommerce/ | No date | Page lists tax classes only | High | Absence in one doc, not proof of absence everywhere |
| 16 | WooCommerce core `WC_Customer` has `is_vat_exempt` / `set_is_vat_exempt`, session-based, `@since 3.0.0` | https://github.com/woocommerce/woocommerce/blob/trunk/plugins/woocommerce/includes/class-wc-customer.php | trunk checked 2026-11-26 | "Stores if user is VAT exempt for this session." | High | File view truncated; this is the developer hook that exemption plugins use |
| 17 | Official WooCommerce Tax Exempt extension: customers upload certificate/file in My Account, admin approves/rejects; named customers skip upload; user roles can be exempted; optional guest message | https://woocommerce.com/document/tax-exempt-plugin/ | Page undated (images 2019) | "specify user roles which are exempted from tax" | High (features) | Price and version not on the page: check product page before quoting. Behavior with Cart/Checkout blocks not stated on this page |
| 18 | WooCommerce support staff said years ago that core does not include role-based tax exemption because tax rules vary | https://wordpress.org/support/topic/zero-tax-by-user-role/ | ~2018 thread, closed | Plugin support recommended plugins or code | Medium | Old; use only as "this question has been asked for years", not as current behavior |
| 19 | Role-based exemption only works for logged-in accounts; guests are still taxed unless a plugin offers a claim flow | https://wordpress.org/plugins/tax-exemption-woo/ and the Tax Exempt doc (#17) | Plugin page undated | Search summary of plugin FAQ/changelog | Medium | Not fully read; verify on the plugin pages before drafting. One changelog reportedly fixed exempt customers charged VAT when exemption session reset during checkout updates; verify |
| 20 | Shopify merchants report B2B company exemptions failing with Avalara until the company location was keyed with a `b2b:` prefix; one fixed by switching Manual to Basic tax; an earlier reply said exemptions only worked on a logged-in standard customer account | https://community.shopify.com/t/not-want-to-charge-sales-tax-to-b2b-customers-with-resale-certificate-on-file/88537/1 | Posts Jan 2022 to May 2024 | Multiple replies (read in full) | Low-Medium (anecdotal) | Community anecdote, not Shopify documentation. Use only as "merchants report" and label anecdotal. Shopify later reportedly fixed the issue (Feb 2024 reply) |
| 21 | Texas: sellers should keep accepted resale certificates 4 years; a sales tax permit number/copy is not a substitute for a resale certificate; blanket certificate OK when buyer purchases exclusively for resale | https://www.comptroller.texas.gov/taxes/sales/faq/resale.php | No date | "should be retained in the seller's books and records for four years" | High (for Texas only) | State-specific. Use as ONE worked example of "rules vary by state", never as national rule |
| 22 | Multistate Tax Commission Uniform Sales and Use Tax Certificate: seller decides to accept, state decides validity; MTC cannot guarantee any state accepts it; some states require renewal; revised Oct 14, 2022 | https://mtc.gov/resources/faq-uniform-sales-and-use-tax-certificate/ | Form revised 2022-10-14 | Page says it "cannot guarantee that any state will accept this certificate" (paraphrase of long sentence) | High | State list did not come through the fetch; do not name states |
| 23 | TaxJar certificate upload needs API-integrated platform (names Magento, NetSuite, WooCommerce), Professional sellers only, PDF only, no auto expiry alerts ("self-managed") | https://support.taxjar.com/article/930-customer-exemption-certificates | Last updated 2024-07-15 | "this will need to be self-managed" | Medium | Article is 2024; TaxJar product status/ownership in 2026 not verified. Prefer generic wording ("tax provider that stores certificates") |
| 24 | Virtina 42393 already states the plugin enforces an exemption flag but does not judge whether a certificate is valid, and that expiry needs a recurring reminder | https://virtina.com/woocommerce-b2b-pricing-and-access-setup/ | 2026-06-22 | Fetched | High | Internal; keep new post consistent, do not copy phrasing |

### Version / plan / date dependence (call out in draft)

- Shopify: plan access to B2B companies changed 2026-04-02 (all four plans now). Direct company catalogs, partial payments, deposits Plus only. UI labels (Manage tax settings, Collect tax unless exemptions apply) are as of this check.
- Shopify Avalara `b2b:` prefix issue is a 2023-2024 anecdote; behavior may have changed. Test, don't assume.
- BigCommerce: customer-group method needs a plan with customer groups (article says Growth or higher); verify against current plan page at drafting.
- Adobe Commerce: docs updated 2026-10-27 describe classes and rules only; exemptions in practice come from tax-provider extensions. Version-specific (2.4.x) behavior of extensions not verified.
- WooCommerce: core has an exemption flag in code, no admin UI. Plugin behavior with Cart/Checkout blocks vs classic shortcode is unverified (one changelog/support report suggests problems; verify).
- Tax law: certificate acceptance, good-faith rules, retention periods, and state forms vary. Post must say it is not tax advice and tell readers to confirm with their state revenue department or CPA.

## 4. What users actually ask (forums; Google PAA not available)

Reddit is blocked from this tool, and Google PAA cannot be fetched. Questions below come from the Shopify community thread (#20), the WordPress.org thread (#18), plugin FAQs and competitor FAQ sections. Treat as shaped-by-sources, not measured search volume.

- Can I charge sales tax to retail customers but not to B2B buyers who have a resale certificate?
- Why is my tax-exempt wholesale buyer still being charged tax at checkout?
- Does the buyer have to be logged in for the exemption to work? What about guest checkout?
- Do I need a separate certificate for each state a customer ships to?
- Is an EIN or sales tax permit number the same as a resale certificate? (Texas page says a permit number is not a substitute.)
- How do I track certificate expiry dates?
- Does tax exemption work on draft or manually created orders? (Shopify community reports it does not for some cases; not verified in docs.)
- Can WooCommerce exempt a user role from tax out of the box?
- Do I need Shopify Plus to exempt a B2B company?
- What do I do about a buyer who is exempt for some tax types but not others (partial exemptions)? (Community says Shopify Tax did not support partial exemptions at that time; unverified for 2026.)

## 5. Competitive scan (what ranks / what exists)

Search run 2026-11-26 for the primary question plus platform variants. I fetched three of the five I list; other two are search-result titles only.

| Page | Publisher | Date | Fetched? | Angle | Gaps |
|---|---|---|---|---|---|
| https://wholesalehelper.io/blog/tax-exempt-wholesale-customers-shopify/ | Wholesale Helper (sells an app) | 2026-11-09 | Yes, ~1,800-2,000 words | Shopify-only admin how-to, customer vs company location, EU/UK reverse charge, certificates | No other platforms, no guest checkout, no draft orders, expiry only in general terms, app-promotional |
| https://addnetic.com/blog/woocommerce-tax-exempt-setup-guide | Addnetic (sells plugin) | 2026-04-20 | Yes, ~1,800 words | WooCommerce, three methods (code flag, role, plugin), audit trail | WooCommerce only, no guest handling, no block-checkout steps, no expiry process, plugin-pitch |
| https://www.uncap.com/post/shopify-tax-exemption-setup | Uncap | not seen | 403, not assessed | Shopify | Not assessed |
| https://bss-b2b.solutions/shopify-tax-exempt-resale-certificate/ | BSS | not seen | No (title only) | Shopify app | Not assessed |
| https://www.portalsphere.io/articles/tax-exempt-wholesale-shopify | Portalsphere | not seen | No (title only) | Shopify | Not assessed |

Takeaway: results are single-platform and written by app/plugin vendors. Nobody found covers all four platforms side by side, the "why is my exempt buyer still taxed" diagnostic, or the process around the certificate (collect, approve, expire, audit) without selling a tool.

## 6. The gap and recommended angle

Angle: "Your wholesale buyer sent a resale certificate. Now what has to be true for checkout to stop charging them tax, on your platform?" A vendor-neutral, problem-shaped guide:

1. The exemption is two jobs: (a) verify and file the certificate, (b) make checkout recognize the buyer. Platforms only do (b), and only if the buyer is identified (logged-in account, company location, matching email, customer group).
2. Platform-by-platform "what it takes", dated and plan-scoped (Shopify customer vs company location; WooCommerce core flag vs role plugin vs tax provider; BigCommerce group vs tax-exempt code; Adobe Commerce customer class vs provider extension).
3. Diagnostic: "exempt buyer still being charged" symptoms and likely causes (guest checkout, email mismatch, wrong location/group, tax provider not receiving the customer code, draft/manual orders, exemption session resets). Present causes as hypotheses to test, not confirmed diagnoses.
4. Process: certificate intake at registration, approval gate before exempt flag, expiry reminders, state differences (Texas as the single sourced example, MTC form caveat).
5. When to hire help: ERP-driven tax, multi-state, company accounts with many locations.

Original value without inventing cases: a side-by-side "what each platform needs from you" table, a test script (create test exempt account, test guest, test wrong email, test draft order, check order record and invoice), and honest "docs do not say" notes. Any example buyer must be labeled hypothetical. No verified Virtina client case on file for this topic: do not claim one. Ask the user if there is an approved case.

### Suggested outline from user questions (not a fixed template)

- Direct answer intro: what must be true at checkout for tax to drop to zero.
- How does a resale certificate relate to what your platform does? (two jobs)
- How do you set it up on Shopify? (customer vs company location; email match; plan; Avalara anecdote labelled)
- On WooCommerce? (no admin UI in core; flag; role plugin vs official extension vs tax provider; guests; blocks to test)
- On BigCommerce? (customer group + tax zone, or tax exempt code with provider; plan)
- On Adobe Commerce? (customer class + rules, provider extension; docs silence stated)
- Why is my exempt buyer still being charged? (diagnostic list with checks)
- What should you collect and when to re-check it? (certificate intake, expiry, state differences, not-tax-advice)
- Table: platform | where exemption lives | what the buyer must do | main limit | date checked.
- Hire-help section with service link.
- FAQ only for questions not already answered above.

## 7. Semantic term list (MUST-FOLLOW 4b needs 10-15)

resale certificate, sales tax exemption, tax-exempt buyer, customer group, customer tax class, company location, exemption certificate, certificate expiry, blanket certificate, nexus, tax zone, tax provider, Avalara, TaxJar, tax exempt code, guest checkout, draft order, wholesale account, B2B registration approval, ship-to state, audit trail, net terms.

## 8. Internal link candidates (all exist; WebFetch loaded each. The tool does not return HTTP status, so publisher must re-verify 200 with redirects off)

| Anchor idea (clean noun phrase) | URL | Purpose | Status |
|---|---|---|---|
| WooCommerce B2B pricing and access setup | https://virtina.com/woocommerce-b2b-pricing-and-access-setup/ | Customer groups/roles and its short tax section; link from WooCommerce part | Loaded, 2026-11-26 |
| Shopify B2B on an existing store | https://virtina.com/b2b-on-existing-shopify-store/ | Company location, wholesale apps | Loaded |
| BigCommerce vs Shopify for B2B | https://virtina.com/shopify-or-bigcommerce-for-wholesale/ | Company accounts/platform choice | Loaded |
| BigCommerce B2B Edition setup | https://virtina.com/bigcommerce-b2b-edition-setup-quick-wins/ | BigCommerce customer groups | Loaded |
| WooCommerce B2B customer portal | https://virtina.com/woocommerce-b2b-customer-portal/ | Registration/approval and account features | Loaded |
| Adobe Commerce B2B features | https://virtina.com/adobe-commerce-b2b-features/ | Adobe part | Final URL not confirmed by tool (share links point here). Verify. Alternate: id 38095 `a-comprehensive-guide-to-adobe-commerce-b2b-features` |
| Tax service providers for US eCommerce | https://virtina.com/tax-service-compliance-providers-for-ecommerce-businesses/ | Provider/certificate management background (page, not post) | Loaded |
| B2B ecommerce development | https://virtina.com/b2b-ecommerce-development/ | Service CTA | Loaded |
| WooCommerce development services | https://virtina.com/platforms/woocommerce-development-services/ | Service CTA (the /platforms/ form per rules) | Returned in pages REST |
| Contact | https://virtina.com/get-in-touch/ | CTA (canonical per MUST-FOLLOW; not re-fetched this run) | Verify |
| WooCommerce ERP integration | https://virtina.com/woocommerce-erp-integration/ | Customer code sync to ERP | Loaded |

Rules reminder: 5-10 internal links in body only, none promotional ("our"), no competitor domains, max 2 external links. External links to prefer: Shopify help (tax-overrides) and BigCommerce support article. Others (Adobe, Texas, MTC, WooCommerce doc) can be named in text with the source/date, but the cap of 2 external links means most register URLs stay in the claim-to-source ledger rather than the article. Flag this tension to the analyzer.

## 9. Uncertainties and blockers for drafting

1. Reddit and Google PAA not reachable; user questions are forum-derived.
2. Shopify docs do not state plan names for customer-level or location-level exemptions; April 2026 inference needs a hedge or a check in a live admin.
3. Adobe Commerce native exempt handling is undocumented in the pages checked. Do not state a "zero-rate class" recipe as fact.
4. WooCommerce plugin behavior with Cart/Checkout blocks and guests not fully verified; Tax Exempt extension price/version not on its doc page.
5. Shopify Avalara `b2b:` prefix and "draft orders don't honor exemptions" are community claims. Keep as "merchants report" or cut.
6. Tax law differs by state. Only Texas and the MTC form are sourced. No claim about other states' retention, good faith, or acceptance.
7. No verified Virtina client case. Hypothetical example must be labeled. Ask the user for an approved case if wanted.
8. `published-posts-inventory.md` is stale (2026-09-09); the live-titles file covers only the last 300 posts. Analyzer should run the formal uniqueness audit file.
9. Sources date caveat: several help pages have no visible date; "date checked 2026-11-26" is the only date for them.
