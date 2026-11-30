---
title: "How do you stop charging sales tax to tax-exempt B2B buyers at checkout?"
client: virtina
date: 2026-11-26
topic: Making checkout recognize tax-exempt (resale certificate) B2B buyers on Shopify, WooCommerce, BigCommerce and Adobe Commerce, plus a diagnostic for exempt buyers who still get taxed
audience: B2B eCommerce managers and owners at US manufacturers, distributors and wholesalers, plus DTC founders adding a wholesale channel
stage: brief
slug: tax-exempt-b2b-buyers-checkout
research: clients/virtina/output/research/tax-exempt-b2b-buyers-checkout-2026-11-26.md
uniqueness_audit: clients/virtina/output/research/uniqueness-audit-2026-11-26.md
format: D (decision playbook, standard frame, conversational voice)
author: Gigi JK (WP user 9)
---

# Brief: How do you stop charging sales tax to tax-exempt B2B buyers at checkout?

Fact source: the research file. "R#" below is that file's section 3 register number. Checked-as-of date for every platform, plan and UI-label fact: 2026-11-26. Recheck on publish day.
Voice source: `reference/conversational-voice.md` (2026-11-26) on top of the client's voice.md. Section 11 below has the voice notes and a written voice sample.

## 0. Status and blockers (read first)

Brief is ready for drafting. The article is **NOT READY FOR PUBLICATION** until these clear (master manual section 17):

| # | Blocker | Gate | Owner / fix |
|---|---|---|---|
| B1 | Live REST sweep not re-run in this pass (no fetch tool). Needed: `pages?per_page=100&status=publish` (paginate) and `search?search=tax exempt` and `search?search=resale certificate`, matched on slug and fetched H1. The researcher ran the posts and search calls on 2026-11-26 and found no owner of the keyword. | Uniqueness (MUST-FOLLOW 1, pre-check 0) | Orchestrator, before drafting. Report any hit not in the audit table. |
| B2 | Slug check 2. `tax-exempt-b2b-buyers-checkout` shares TWO words (b2b, checkout) with `b2b-ecommerce-checkout-best-practices` (32043). The literal rule says reject. Both words are generic site-wide tokens, 32043 has no tax content, and the slug is user-locked. | Uniqueness | **User decision:** waive for this slug, or switch to fallback `tax-exempt-wholesale-buyers` (one shared word with any live slug). Brief keeps the locked slug until told otherwise. |
| B3 | `competitor-analysis-2026-11-26.md` does not exist (MUST-FOLLOW 4c). Research section 5 has the facts: 2 pages fetched (Wholesale Helper, Addnetic), 1 got 403 (Uncap), 2 title only (BSS, Portalsphere). | Pre-publish checklist | Orchestrator: save the file honestly, or fetch the 3 unassessed pages. |
| B4 | Redirect-not-followed 200 check on all 10 internal URLs and both external URLs. Adobe B2B final URL unconfirmed (`/adobe-commerce-b2b-features/` is post 38078, alternate 38095). `/get-in-touch/` not re-fetched. WebFetch gives no status, so use REST or a header check with redirects off. | Gate 2, 3 | Publisher, before any PUT. |
| B5 | Publish-day recheck of: Shopify tax-settings labels and the 2026-04-02 B2B plan changelog (R1, R4, R6), BigCommerce plan wording for customer groups (R9), WooCommerce Tax Exempt extension page for price, version and block-checkout support (R17), Texas and MTC pages (R21, R22). Several help pages carry no date. | Gate 1, 7, 8 | Creator at draft, publisher at push. |
| B6 | No approved Virtina client case on tax exemption. All examples stay hypothetical and labelled. | Gate 4 | Locked. Ask the user only if they want a real case swapped in. |
| B7 | Format recency is only partly confirmable (7 of the last 10 formats have no brief on file, see section 3). | MUST-FOLLOW 11 | Publisher confirms when refreshing the inventory. |
| B8 | Human editorial approval, and a human read of the "not tax advice" wording and the 3 PAA definitions, before going live. | Gate 10 | User. |

Decisions for the orchestrator to relay:
1. **External links.** MUST-FOLLOW 6 forbids platform-vendor domains as "competitor domains" (it names shopify.com and bigcommerce.com) and caps externals at 2. Research suggested Shopify Help and BigCommerce Support as the two externals. This brief does NOT do that. Locked externals are two neutral primary sources, Texas Comptroller and Multistate Tax Commission. Platform facts are cited in plain text ("Shopify Help Center, tax overrides page, checked 2026-11-26"). Cost: readers cannot click to platform docs. If the user wants platform links, that needs an explicit exception.
2. **FAQ count.** MUST-FOLLOW 4b says 6 to 8 FAQs, the master manual says no forced count and FAQs add only new questions. Manual wins, so this brief locks **4 FAQs** and **3 PAA**.
3. **Featured image size.** MUST-FOLLOW section 3 says 1340x512 (2.617:1, file at least 1895 px wide). Section 9 and visual-specs still say 1309x500. Same ratio. Follow section 3. Body images q94, 4:4:4.
4. **Demand is unquantified** (no Trends run, Google PAA unreachable). Never call the topic high-volume.

## 1. Thesis

> A tax-exempt B2B buyer stops being taxed only when checkout can identify that buyer at the moment it calculates tax, so treat an exemption as two jobs, verifying the certificate and then making the account recognizable, and test for identity gaps before you blame the tax settings.

Not a plugin ranking. No product is recommended.

## 2. Why this angle, why now, why Virtina

- **Scored angles (1 to 5):** (a) "Exemption is two jobs, and the failure is an identity gap" (originality 5, audience fit 5, brand fit 5, evidence 4). (b) "Platform-by-platform setup guide" (originality 2, audience fit 4, brand fit 4, evidence 4). (a) wins. The platform setup stays, as one H2 with a table, because it serves (a).
- **Gap:** the three fetched ranking pages are single-platform and vendor-written (a Shopify app, a WooCommerce plugin, one unassessed). None covers all four platforms side by side, the "exempt buyer still taxed" diagnostic, or the certificate process around the flag. Virtina's own coverage is one 233-word H2 on WooCommerce only (42393) and passing mentions.
- **Why now:** Shopify moved core B2B (companies, locations, net terms) to Basic, Grow, Advanced and Plus on 2026-04-02 (R6), so more small wholesale stores are about to hit the exemption question. Adobe's tax docs were updated 2026-10-27 (R13) and still describe classes, not exempt customers.
- **Why Virtina:** brand themes 1 (B2B done right), 5 (platform fit) and 6 (fix revenue-leaking checkout issues). Platform-neutral with stated opinions. Virtina may state factual services (B2B development, WooCommerce development) as a next step. It may NOT claim tax-exemption projects, results or clients.

## 3. Format choice and uniqueness record

### Format
1. **Chosen: Format D (decision playbook) inside the standard frame** (H1, byline, featured image, Summary, Introduction, TOC, body, PAA, Conclusion, FAQ, bio). Not Format B. The LTL post (44283) went live today as B and the user asked for a different format.
2. **Reason (one sentence):** The reader walks a sequence (collect and approve, flag the account, test, diagnose, keep it current) and each step ends in a rule of the form "if X, then Y", which is exactly the Format D pattern.
3. **Recency check, last 10 live posts by date** (44283, 44254, 27047, 44243, 44225, 44163, 44145, 44143, 44119, 44098; inventory is stale to 2026-09-09, so formats come from briefs on file): confirmed 44283 = B, 44243 = D, 44119 = A. **No brief on file, unconfirmed:** 44254, 27047 (refresh), 44225, 44163, 44145, 44143, 44098.
4. **Overused or at risk, skipped:** A is confirmed 1 of 10 but 44254 (agency comparison), 44145 and 44143 (diagnostics) are very likely A, which could put A at 4, so A is skipped. B skipped (used today by 44283, user request). C skipped (not a ranked-opinion list). E skipped (not contrarian). F skipped (no client result may be named). D is confirmed 1 of 10, so it passes the "not 3 or more" rule.
5. **Caveat:** D reaches 3 only if at least two of 44225, 44163, 44098 (all unconfirmed, 44098 was "possibly D" in an earlier brief) are D. If the publisher confirms that, A is also likely at its ceiling, so this becomes a user call. The outline works unchanged under either label, only the label and the "decision line" habit change.
6. **Format D obligations for the creator:** body sections are sequenced phases. Q1, Q2, Q3, Q5, Q6 each end with one sentence starting "If" (locked in section 5). Q4 ends with the test checklist. Never end a section with "it depends".

### Uniqueness record (full detail in the audit file)
- Pre-check 0 (pages): page 37143 is the only tax-related page, a provider roundup. Pending B1 re-run.
- CHECK 1 title PASS. CHECK 2 slug: substring PASS, literal 2-word overlap with 32043 (decision B2). CHECK 3 keyword PASS. CHECK 4 angle PASS (42393 is WooCommerce only, 233 words). CHECK 5 cluster PASS on the sub-niche, borderline on the broad "sales tax" reading (the audit explains).
- **Phrasing guard:** do not reuse sentences from 42393, 43876 (its line "core tax guide does not cover tax-exempt customers, so plan that separately") or 40578. Run the 8-gram diff on text stripped of `<style>` and inline style. Do not reuse anything from the unpublished June 2026 draft `woocommerce-vs-shopify-b2b-wholesale`, including its quoted Shopify sentence about certificates, which was never verified.

## 4. Audience and intent

- **Reader:** ecommerce manager or owner at a US wholesale, distribution or manufacturing company, or a DTC brand that just opened a wholesale channel. Has buyers sending resale certificates. Is invoicing around tax by hand, or just saw an exempt buyer charged tax.
- **Picture one person:** a store owner who got an angry email from a buyer, "why is tax on my order, I sent you my certificate". Write to them.
- **Intent:** troubleshooting plus how-to, late consideration to implementation. One purpose: get the buyer recognized so tax drops, then keep it that way.
- **Scope statement (Introduction):** US sales tax, platform facts checked 2026-11-26, no tax advice, no prices, no state rules beyond one named example.
- **Not for:** VAT, EU or UK reverse charge, GST, or exemptions for non-resale reasons (nonprofits, government). Say so in one sentence in the Introduction scope line so nobody is misled.

## 5. Structure (locked H2 order, wording and first sentences)

Target 2,000 to 2,400 words (standard 1,500 to 2,500, three body images). Paragraphs max 3 sentences, sentences max 20 words, no em dashes in any form, no semicolons, no exclamation marks, sentence-case headings, 13 H3s planned (min 6). H2 Template D wrappers, H3 style `<h3 style="color:#43627f;font-size:22px;">`. Every H2 has an `id` matching the TOC.

**H1 (locked):** How do you stop charging sales tax to tax-exempt B2B buyers at checkout?
**Byline:** Gigi JK. Visible line "Platform facts checked November 26, 2026" in the Introduction and in table captions. Visible "Updated" date only if the publisher really revises.

### Summary block (Template A), locked text
- P1: "Checkout stops taxing a wholesale buyer only when your store recognizes that buyer as exempt when it calculates tax. On all four platforms, that means a flag on the right account, not a certificate sitting in your inbox."
- P2: "Setup differs on Shopify, WooCommerce, BigCommerce and Adobe Commerce (docs checked 2026-11-26). If a buyer is still taxed, test for an identity gap first, such as a guest checkout or a mismatched email."
- Key Takeaways block: **omit** (the Summary carries the answer, manual section 6 forbids repeating it).

### Introduction (Template B), about 120 words, no links, no stat
Locked beats and a written sample are in section 11 (the voice sample is the intended Introduction, the creator may tighten it but must keep: the "filed but still taxed" scene, "a certificate is paper, checkout can't read it", the roadmap in 3 short sentences, the checked-as-of date, and the not-tax-advice line). Add the scope sentence from section 4 ("This covers US sales tax. VAT and reverse charge are a different job.").

### TOC (Template C, `toc-working-template.html`), 9 items
The 6 body questions, People also ask, Conclusion, Frequently asked questions. Ids: `what-makes-checkout-exempt`, `certificate-before-flag`, `platform-exemption-setup`, `exempt-buyer-still-taxed`, `keep-exemptions-current`, `when-to-hire-developer`, `people-also-ask`, `conclusion`, `faq`.

### Q1. What has to be true for checkout to stop charging a buyer tax? (id `what-makes-checkout-exempt`)
- **H2 text (locked):** What has to be true for checkout to stop charging a buyer tax?
- **Locked first sentence:** "Checkout stops charging tax when your store can tell, at the moment it calculates tax, that the buyer is exempt."
- Points: the exemption is two jobs. Job one is yours, collect the certificate and decide to accept it. Job two is the platform's, recognize the account and drop tax. The platforms in this post do job two only. None of the platform docs checked describes checking a certificate against a state record, and tax providers vary, so ask yours what it does (state as "docs checked", not as a universal claim).
- Plain-words framing for the reader: "The certificate is paper. Checkout can't read paper. It can read an account, a group or a location."
- Under 200 words, so no H3 needed.
- Decision line (locked): "If checkout can't tell who the buyer is, the certificate won't change the tax."
- Links: none.

### Q2. What should you collect before you mark a buyer exempt? (id `certificate-before-flag`)
- **H2 text (locked):** What should you collect before you mark a buyer exempt?
- **Locked first sentence:** "Collect the buyer's resale certificate and approve it yourself before any account gets an exempt flag."
- Support: the flag does not judge validity. 42393 already says a plugin enforces the flag without judging the certificate (R24), so stay consistent without copying phrasing. Platform docs checked describe flags, not validity checks (say "docs checked").
- H3 **Is a sales tax permit number the same as a resale certificate?** Texas Comptroller says a permit number or a copy of the permit is not a substitute for a resale certificate (R21). State it as "Texas's rule", one example, and say other states differ and the reader should ask theirs. External link 1 here: anchor "Texas Comptroller resale FAQ", `target="_blank" rel="noopener noreferrer"`. No other state named.
- H3 **Who should approve a certificate in your store?** Virtina's view (labelled): one named person approves, and the exempt flag is set only after approval. Registration forms can collect the file and hold the account as pending until approved. Link: "WooCommerce B2B customer portal" (42202), one factual clause about registration and approval features.
- Decision line (locked): "If nobody owns approval, name one person before you flag a single account."
- **Body image 1 after this H2.**

### Q3. How do Shopify, WooCommerce, BigCommerce and Adobe Commerce handle tax-exempt buyers? (id `platform-exemption-setup`)
- **H2 text (locked):** How do Shopify, WooCommerce, BigCommerce and Adobe Commerce handle tax-exempt buyers?
- **Locked first sentence:** "Each platform stores the exemption in a different place, so you set it up differently on each one."
- Use "Adobe Commerce (Magento)" on first mention, then "Adobe Commerce". Never write "cannot" about a platform without "natively", the page and the date.
- **One platform table (Template N), 4 rows, same four criteria, row order Shopify, WooCommerce, BigCommerce, Adobe Commerce.** Columns: Platform | Where the exemption lives | What the buyer must do | Main gap to check. Caption (14px): "Checked 2026-11-26. US sales tax only. Sources named in each cell. 'Not stated' means the page checked is silent, not that the feature is missing."

| Platform | Where the exemption lives | What the buyer must do | Main gap to check |
|---|---|---|---|
| Shopify | On the customer (Manage tax settings: collect tax, don't collect tax, or collect tax unless exemptions apply), or on each company location (Shopify Help Center, tax overrides and companies pages) | Check out with the same email as the customer account. The page does not say whether login is required | Location exemptions follow B2B plan access. The pages checked name no plans |
| WooCommerce | Not in the core tax settings doc, which covers tax classes. In practice a plugin (role or approved certificate), a tax provider, or custom code on a core exempt flag (WooCommerce docs, core code) | Be logged in to the exempt account. A role cannot apply to a guest | The official Tax Exempt extension doc is undated and does not mention Cart and Checkout blocks |
| BigCommerce | A tax-exempt customer group excluded from your tax zone, or a Tax exempt code on the customer record when an automatic tax provider is connected (BigCommerce Support article) | Be signed in to an account in that group, or have the code on the record (the sign-in part is Virtina's inference from how groups work) | Customer groups need a plan that includes them, Growth or higher per the article. Recheck plan names |
| Adobe Commerce | Tax is customer tax class x product tax class x rate, with classes assigned to customer groups (Adobe Experience League, updated 2026-10-27). Certificate handling comes from provider extensions | Sign in as a customer in the group mapped to the class, or the account the provider extension manages | The core docs checked do not describe an exempt-customer setting. Extension support varies by version |

- H3 **Shopify: customer or company location?** First sentence direct. Customer-level: Customers, then the customer, then Manage tax settings, three options, exemptions chosen from a "Select exemptions" list; customer exemptions take precedence over tax overrides (R1, R3). Company-level: tax IDs and exemptions are per location, edited from the location page (R5). "Don't collect tax" at location level added 2024-09-05 (R7, optional, include only as one dated clause). Same-email rule (R2). Plan wording: ONE sentence, hedged: location exemptions are available "on plans that support Shopify B2B", per the tax settings page (R4), and the FAQ gives the inference. Do NOT name plans here. Links: "Shopify B2B channel setup" (40578). Add no Avalara `b2b:` prefix story and no "draft orders ignore exemptions" claim (community only, cut).
- H3 **WooCommerce: what do you add on top of core?** The core tax settings doc covers tax classes and rates, not exempt customers (R15, "doc checked"). Core code does include an exempt flag on the customer object, session-based, since 3.0.0 (R16), which exemption plugins use, so this is developer territory. The official Tax Exempt extension doc: customers upload a certificate in My Account, an admin approves or rejects, named customers can skip the upload, roles can be exempted, optional guest message (R17). Name no price, no version, no other plugin. Link: "WooCommerce B2B pricing setup" (42393), clause about customer groups and roles.
- H3 **WooCommerce: what happens with guests and the block checkout?** A role needs a login, so a guest can't inherit a role exemption, and some plugins may offer a claim step, check yours (R19, logic plus Medium confidence, label "check the plugin's docs"). The Tax Exempt doc checked does not say how it behaves with Cart and Checkout blocks, so test on the checkout your store runs. Decision rule: "If you take guest orders, test a guest exemption before you promise one."
- H3 **BigCommerce: customer group or tax exempt code?** Basic tax method: make a tax-exempt customer group, set other groups in the tax zone to "Only customers in these groups", and add a 0% zone if the default zone rate is above 0% (R9). With an automatic tax provider: set the Tax exempt code on the customer record, valid codes come from the provider (Avalara or TaxJar matrices) (R10). BigCommerce says it can't give tax advice (R11, use in one clause). Cut the 1,000-group edge case (R12). Links: "BigCommerce vs Shopify for B2B" (43907), "BigCommerce B2B Edition setup" (39962).
- H3 **Adobe Commerce: where do the core docs stop?** Core tax: customer class x product class x rate, with an example that maps the Wholesale customer group to a Wholesale tax class (R13). The docs checked do not mention tax-exempt customers. Certificate upload and management comes from provider extensions, for example an Avalara listing on the Adobe Commerce Marketplace says admins can upload and manage US and Canada certificates (R14, "per the listing, vendor-written, version-dependent"). **Do NOT describe a zero-rate tax class recipe, an "exclude this class" setting, or the archived Vertex v2.3 steps.** Say plainly: "Ask your developer or provider which extension handles this for your version." Link: "Adobe Commerce B2B features" (38078, URL to confirm, B4).
- Decision line (locked, after the last H3): "If your platform's flag lives on an account, make sure the buyer checks out as that account."
- **Body image 2 after this H2.**

### Q4. Why is your tax-exempt buyer still being charged tax? (id `exempt-buyer-still-taxed`)
- **H2 text (locked):** Why is your tax-exempt buyer still being charged tax?
- **Locked first sentence:** "An exempt buyer usually still gets taxed because checkout didn't recognize the account when it calculated tax."
- Second sentence (locked direction): the causes are a short list, and they're hypotheses to test, not diagnoses.
- H3 **Which causes should you test first?** Diagnostic table (Template N, second table). Columns: Symptom | Likely cause (a hypothesis) | Safe first test. Caption: "Hypotheses to test, not confirmed diagnoses. Sources named where a doc supports the cause." Rows locked:
  1. Buyer taxed, ordered as a guest | Checkout couldn't tie the order to the flagged account. A role-based exemption needs a login, Shopify wants the matching email (Shopify Help Center) | Place a test order logged out, then logged in, same cart, and compare the tax lines
  2. Buyer taxed, has a second account or a different email | The flag sits on another account (Shopify email rule) | Search customers by name and email domain and see which record carries the flag
  3. Shopify company buyer taxed at one address | Company exemptions are set per location, not for the whole company (Shopify companies page) | Open the company, check each location's tax settings
  4. BigCommerce buyer taxed | The group isn't excluded in the tax zone, or the default zone rate is above 0% with no 0% zone (BigCommerce Support article) | Review the zone settings, then test with an account in the group
  5. Tax provider connected, exemption ignored | The provider never received the exempt code or certificate. Hypothesis, no doc says this is common | Check the code on the customer record, then the provider's own transaction log if it has one. Link: "tax service providers" (page 37143) in this row's lead-in sentence, not in the cell
  6. WooCommerce buyer taxed after a plugin or checkout change | The plugin may not support Cart and Checkout blocks. The docs checked don't say | Test classic and block checkout on staging before changing live tax settings
- H3 **What should a tax-exempt test order check?** Template F bullet list, genuinely list-shaped, on staging or in test mode (Gate 8: no live tax change without a tested rollback). Items (Virtina recommendations, labelled, no sample size standard): a test buyer flagged exempt with a test certificate on file; an order logged in, tax line is zero; the same cart as a guest; the same cart from a different email; an order to a second ship-to address or company location; a staff-placed order if your reps place orders; the order record and invoice show the tax line and point to the certificate on file; a normal retail account still gets taxed; remove the flag and retest.
- H3 **Hypothetical example: approved Monday, taxed Tuesday.** Label in the H3 and in the first sentence ("This is a hypothetical example, not a client project."). Locked content: a distributor approves a buyer's certificate on Monday and flags the account. On Tuesday a purchasing coordinator on the buyer's team places the order from a different email. The flag sits on the first account, so checkout never sees it. State no tax amount, no revenue, no percentage. Close with the point that the rates were fine and the identity was wrong (rewrite freely, keep meaning).
- Decision line (locked, end of the H3 above the checklist is not required, put it at section end): "If a test order still shows tax, fix who checkout thinks the buyer is before you touch a rate."
- **Body image 3 after this H2.**

### Q5. How do you keep exemptions from going stale? (id `keep-exemptions-current`)
- **H2 text (locked):** How do you keep exemptions from going stale?
- **Locked first sentence:** "Give every exempt account a review date, and remove the flag if the certificate lapses."
- H3 **When does a certificate expire?** Some states require renewal, and the Multistate Tax Commission's uniform certificate can't guarantee any state accepts it (R22; keep the acceptance point for the FAQ and use only "some states require renewal" here). External link 2: anchor "Multistate Tax Commission certificate FAQ". Name no state. Say nothing of the platforms removing flags automatically: the pages checked don't describe it (state as "not stated in the docs checked").
- H3 **How long do you keep the certificate?** Texas says to keep an accepted certificate four years (R21), one example, other states differ, ask yours. Plain-text reference, the Texas link is already used in Q2.
- H3 **Where should the exemption record live?** Virtina's view (labelled): keep the certificate file, approval date, approver and expiry on the account, and if your ERP already holds exempt status, sync it instead of keying it twice. Link: "WooCommerce ERP integration" (42108), one factual clause.
- Decision line (locked): "If you can't say when a buyer's certificate lapses, add the date today."

### Q6. When should you bring in a developer? (id `when-to-hire-developer`)
- **H2 text (locked):** When should you bring in a developer?
- **Locked first sentence:** "Bring in a developer when exemptions depend on your ERP, several ship-to states, or company accounts with many locations."
- Triggers, labelled Virtina's view: a tax provider that must receive customer codes, exemptions that must sync from an ERP, guest or staff-placed orders that need exemption, a custom approval flow, a plugin that doesn't fit the checkout. Factual next-step sentences allowed: Virtina handles B2B builds, integrations and custom plugin development (brand.md). **Never say Virtina has built, tested or measured tax-exemption projects.**
- Links: "B2B eCommerce development" (`/b2b-ecommerce-development/`) and "WooCommerce development services" (`/platforms/woocommerce-development-services/`), one factual sentence each.
- Decision line (locked): "If exemptions cross your ERP, several states and many locations, get a developer review before you promise buyers anything."
- No "reach out". Use "contact" or "talk to us" if a CTA line is needed, with no link (the body is at the 10-link ceiling).

### People also ask (Template H), 3 questions, 2 to 3 sentence answers, no links
1. **What is a resale certificate?** A form a buyer gives a seller to say the goods are bought to resell, so the seller doesn't collect sales tax on that sale. Rules and forms vary by state. (Definitional, human to confirm, B8.)
2. **What is a blanket resale certificate?** One certificate that can cover repeat purchases from the same seller. Texas, for example, allows one when a buyer purchases exclusively for resale (R21). Ask your state whether it does.
3. **What is a customer tax class?** A label on a customer group that tax rules combine with the product's tax class and a rate to decide the tax. Adobe's docs use Wholesale as an example class (R13).

### Conclusion (Template I), 2 short paragraphs, white text, NO links, no "in conclusion", no button
Beats: a certificate is paper and checkout reads accounts, so flag the right account and test as the buyer would order. Put a review date on every exempt account. End with one plain sentence: if exemptions touch your ERP or several states, a developer review of the checkout flow is the next step. No repeat of the Summary wording.

### FAQ (Template J), exactly 4, no links, answers 1 to 3 sentences, new questions only
1. **Do I need a separate certificate for each state a buyer ships to?** Ask each ship-to state's revenue department, because the rules vary by state. The Multistate Tax Commission offers a uniform certificate but says it can't guarantee any state will accept it (R22). Your CPA can set your acceptance rules.
2. **Does tax exemption work on draft or staff-created orders?** The docs checked don't say, on any of the four platforms. Create one for a test buyer and read the tax line before you rely on it. If your reps place orders for buyers, make that test part of your setup.
3. **Do I need Shopify Plus to exempt a B2B company?** Probably not, but confirm in your admin. Shopify's tax settings page says company location exemptions are available on plans that support Shopify B2B. Shopify's changelog dated 2026-04-02 put core B2B on Basic, Grow, Advanced and Plus, so those plans likely qualify. That's Virtina's reading, because neither page names plans for tax exemptions.
4. **Who decides if a certificate is good, you or the state?** You decide whether to accept it, and the state decides whether it's valid, per the Multistate Tax Commission's FAQ (R22). That's why intake matters. It's also a question for your CPA, not this post.

The FAQ is one block, mirrored word for word in FAQPage JSON-LD. Dropped for lack of a source: partial exemptions, EIN vs certificate, expiry alerts in tax providers, Shopify and Avalara prefix issue.

## 6. Handling the research uncertainties (binding)

| Uncertainty | Decision | Where |
|---|---|---|
| Shopify plan names for exemptions (R4, R6) | Hedged inference, labelled as Virtina's reading, no plan named in the body. Plain statement of the doc wording plus the dated changelog. Confirm in a live admin if the user can. | Q3 Shopify H3 (doc wording only), FAQ 3 (inference) |
| Adobe Commerce native exemption (R13, R14) | Only provider extensions are described, attributed to a vendor listing. The zero-rate class recipe, "exclude a class" and the archived Vertex doc are cut entirely. | Q3 Adobe H3 |
| Community claims (R18, R20) | Avalara `b2b:` prefix, "draft orders ignore exemptions", Shopify login rule from a 2022 reply, partial exemptions: all CUT. The 2018 WordPress.org thread is cut too. Draft and staff orders appear only as a "test it" instruction and FAQ 2, with "docs don't say". | Q3, Q4, FAQ 2 |
| WooCommerce plugin behavior with guests and blocks (R17, R19) | Guest point is logic ("a role needs a login"), blocks point is "the doc doesn't say, test it". No other plugin is named. No price or version quoted. | Q3 Woo H3s |
| TaxJar certificate details (R23) | Cut. Generic wording only ("tax provider that stores certificates"). | n/a |
| Tax law (R21, R22) | Texas is the single state example, MTC the single multistate source, both attributed. No claim about any other state. "Not tax advice" appears in the Introduction and FAQ 4 points to the CPA. | Q2, Q5, FAQ |
| Reddit and Google PAA unreachable | FAQ and PAA come from forum and plugin-FAQ shaped questions. Say nothing about search volume. | n/a |
| Examples | The only scenario is the hypothetical in Q4. No real client, no figures. | Q4 |

## 7. Claim-to-source register for the creator (allowed wording only)

Research register numbers kept. Date column is the source date, then "checked 2026-11-26" applies to all.

| ID | Allowed use | Source (plain text unless marked LINK) | Source date | Constraint |
|---|---|---|---|---|
| R1 | Shopify customer tax settings offer collect, don't collect, or collect unless exemptions apply, under Manage tax settings | Shopify Help Center, tax overrides | none on page | UI labels as of checked date |
| R2 | Exempt customers need to check out with the same email as the customer account | same | none | Page silent on login. Do not claim a login rule |
| R3 | Customer exemptions take precedence over tax overrides | same | none | optional |
| R4 | Company location exemptions are available on plans that support Shopify B2B | same | none | No plan names |
| R5 | Tax IDs and exemptions are per company location, edited on the location page | Shopify Help Center, companies | none | |
| R6 | Core B2B on Basic, Grow, Advanced, Plus since 2026-04-02 | Shopify changelog | 2026-04-02 | Neither page mentions tax. Inference only, FAQ 3 |
| R7 | "Don't collect tax" at company location level added 2024-09-05 | Shopify changelog | 2024-09-05 | optional clause |
| R9 | BigCommerce group method, zone settings, 0% zone | BigCommerce Support article | none | Plan wording recheck |
| R10 | Tax exempt code on the customer record with an automatic tax provider | same | none | provider-specific |
| R11 | BigCommerce says it can't give tax advice | same | none | |
| R13 | Adobe tax = customer class x product class x rate, classes tied to customer groups, Wholesale example | Adobe Experience League, tax classes and rules | 2026-10-27 | Docs silent on exempt customers. No zero-rate recipe |
| R14 | An Avalara listing on the Adobe Commerce Marketplace says admins can upload and manage US and Canada certificates | Marketplace listing | none, labelled 2.4.8-p3 | Vendor marketing, version-dependent |
| R15 | WooCommerce tax setup doc covers tax classes, not exempt customers | WooCommerce docs, setting up taxes | none | Absence in one doc only |
| R16 | WooCommerce core has an exempt flag on the customer object, session-based, since 3.0.0 | WooCommerce core code | trunk 2026-11-26 | Developer detail, optional |
| R17 | Official Tax Exempt extension: upload in My Account, admin approve or reject, named customers skip upload, roles can be exempted, optional guest message | WooCommerce docs, Tax Exempt | undated, images 2019 | No price, version or block claim |
| R19 | A role-based exemption needs a logged-in account | logic, plus plugin docs | n/a | Say "check your plugin's docs" |
| R21 | Texas: permit number is not a substitute for a resale certificate, keep accepted certificates four years, blanket certificate fine when buyer buys exclusively for resale | Texas Comptroller (LINK 1) | none | Texas only, as one example |
| R22 | MTC: uniform certificate, MTC can't guarantee any state accepts it, seller decides to accept, state decides validity, some states require renewal | Multistate Tax Commission FAQ (LINK 2) | form revised 2022-10-14 | Name no state |
| R24 | Virtina post 42393 already says a plugin enforces the flag without judging validity | internal | 2026-06-22 | Be consistent, do not copy phrasing |

**DROPPED:** R8 (not fetched in full), R12 (edge case), R18, R20 (old or anecdotal), R23 (2024 vendor article, status unverified).

### DO NOT CLAIM (binding)
Any tax rate, tax amount, revenue, abandonment or conversion figure. Any state rule other than the Texas items and the MTC items above. That a certificate is "valid in all states" or that a platform "validates" certificates. Any plan name or price as fact for Shopify tax exemptions. A zero-rate class or "exclude class" recipe for Adobe Commerce. Any named WooCommerce plugin other than the official Tax Exempt extension, and no price, version or block-checkout support for it. The Avalara `b2b:` prefix, draft-order, login-rule or partial-exemption anecdotes. "Shopify doesn't collect or store certificates" (unverified quote from the unpublished June draft). That tax law is simple, or any legal conclusion. Any Virtina tax project, client, result or revenue figure. Any ranking, snippet or "AI will cite this" promise. Any ChatSKU mention. A competitor agency or app vendor name.

## 8. Semantic terms (10 to 15, natural prose)
resale certificate, tax-exempt buyer, exemption certificate, customer group, customer tax class, company location, tax zone, tax exempt code, tax provider, ship-to state, guest checkout, wholesale account, certificate expiry, audit trail (add "net terms" only if natural).

## 9. Internal-link ledger (10 links, body only, none in Summary, Introduction, Conclusion, PAA or FAQ)

All come from the research list, which says each loaded by WebFetch on 2026-11-26. **None has passed the redirect-not-followed 200 check (B4).** Anchors are clean noun phrases of 2 to 5 words, no leading article, no gerund, no "our", none repeated.

| # | Anchor | URL | Section | Purpose |
|---|---|---|---|---|
| 1 | WooCommerce B2B customer portal | https://virtina.com/woocommerce-b2b-customer-portal/ | Q2 approval H3 | Registration and approval features (42202) |
| 2 | Shopify B2B channel setup | https://virtina.com/b2b-on-existing-shopify-store/ | Q3 Shopify H3 | Company locations, wholesale apps (40578) |
| 3 | WooCommerce B2B pricing setup | https://virtina.com/woocommerce-b2b-pricing-and-access-setup/ | Q3 Woo H3 | Groups, roles, its short exemption section (42393) |
| 4 | BigCommerce vs Shopify for B2B | https://virtina.com/shopify-or-bigcommerce-for-wholesale/ | Q3 BigCommerce H3 | Company accounts context (43907, no table reuse) |
| 5 | BigCommerce B2B Edition setup | https://virtina.com/bigcommerce-b2b-edition-setup-quick-wins/ | Q3 BigCommerce H3 | Customer groups (39962) |
| 6 | Adobe Commerce B2B features | https://virtina.com/adobe-commerce-b2b-features/ | Q3 Adobe H3 | Adobe B2B context (38078, confirm URL, alternate 38095 slug `a-comprehensive-guide-to-adobe-commerce-b2b-features`) |
| 7 | tax service providers | https://virtina.com/tax-service-compliance-providers-for-ecommerce-businesses/ | Q4 lead-in to row 5 | Provider and certificate management background (PAGE 37143) |
| 8 | WooCommerce ERP integration | https://virtina.com/woocommerce-erp-integration/ | Q5 record H3 | Syncing exempt status from an ERP (42108) |
| 9 | B2B eCommerce development | https://virtina.com/b2b-ecommerce-development/ | Q6 | Service page |
| 10 | WooCommerce development services | https://virtina.com/platforms/woocommerce-development-services/ | Q6 | Service page, `/platforms/` form only |

Never use: `/contact/` (301), `/woocommerce-development-services/` (301), `/ecommerce-migration-services/` and `/ecommerce-development-services/` (404). `/get-in-touch/` is not in the body because the body is at the 10-link ceiling and the Conclusion must stay link-free. Optional swap: replace link 10 with `/get-in-touch/` after verification.

**External (2 max, `target="_blank" rel="noopener noreferrer"`):**
1. https://www.comptroller.texas.gov/taxes/sales/faq/resale.php, anchor "Texas Comptroller resale FAQ", Q2.
2. https://mtc.gov/resources/faq-uniform-sales-and-use-tax-certificate/, anchor "Multistate Tax Commission certificate FAQ", Q5.
Neither is a platform or competitor domain. Publisher confirms both resolve (B4). All platform facts stay in plain text with the page name and "checked 2026-11-26".

## 10. Images (documentary photos of a person in the exact situation of the section; no metaphor, no neon, no concept art, no handshakes)

Quality floor (CLAUDE.md, wins over any lower figure): 2x export, JPEG q94 (checklist asks q94), 4:4:4, never upscale, never resize or recompress to hit file size, inspect each at 100% before upload. Every `src` starts `https://virtina.com/wp-content/uploads/`. `featured_media` is a real media ID. The featured image must not duplicate a body image (the theme prints it on top). No readable tax figures, prices, brand names, logos or website names in any image. Screens show blurred generic admin or checkout layouts only. Real business photo style, not the bright split-panel social style.

| Slot | Displayed | Scene (exact situation) | Placement | Alt text (hand count) |
|---|---|---|---|---|
| Featured | 1340x512 (2.617:1, upload native crop, at least 1895 px wide) | An ecommerce manager at an office desk with a printed one-page certificate form beside a laptop that shows a generic B2B wholesale checkout page. No legible text on form or screen. | top of article | "Ecommerce manager reviewing a signed resale certificate beside a laptop showing a B2B wholesale checkout for tax-exempt buyers" (126) |
| Body 1 | 860x452 (file about 1720x904) | A small distributor owner filing a printed certificate into a folder or tray while a laptop beside them shows a generic customer account record. A wall shelf of boxed goods behind. | after Q2 | "Small distributor owner filing a signed resale certificate into a folder while checking a wholesale customer account on a laptop" (128) |
| Body 2 | 860x452 | An ecommerce developer at a desk with a laptop open on a store admin customer-settings screen (blurred layout, no readable text), a handwritten notebook of platform notes beside it. | after Q3 | "Ecommerce developer at a desk setting a customer tax exemption in a store admin on a laptop with a notebook of platform notes" (125) |
| Body 3 | 860x452 | An ecommerce manager frowning at a laptop test checkout where a highlighted tax line stands out (no readable number), a printed order sheet beside the laptop. | after Q4 | "Ecommerce manager frowning at a test checkout on a laptop where a tax-exempt B2B buyer account is still charged sales tax" (121) |

Alt lengths are hand counts, all in the 80 to 150 range, each recounted by script before upload. Three body images (the standard format allows 2 to 3). Gaps are one section each after Q2, Q3, Q4. If the draft runs under 2,000 words, cut Body 1 first.

## 11. Voice notes (conversational, binding) and voice sample

### How this post should sound
An experienced eCommerce developer talking to one store owner across a table. The reader just got an annoyed email from a wholesale buyer.
- Answer first, in the first sentence of every H2 (locked above). Then explain.
- Say "you". Use contractions (it's, doesn't, can't, you're). Mix short and medium sentences, 20 words max.
- Name the exact screen and field: "Customers, then the customer, then Manage tax settings." "Tax exempt code on the customer record." "My Account." Never "navigate to the relevant settings".
- Ask the reader's question out loud once or twice per section ("So why is the buyer still taxed?") and answer it.
- Have a view and say who something isn't for: "If you only take guest orders, role-based exemption won't help you."
- Acknowledge the situation plainly ("This is the email nobody enjoys getting.") without drama.
- Hypotheticals are labelled ("Say you...", "Hypothetical example:"). No invented clients, no "we've seen", no "in our experience", no invented quotes, no fake first-person stories.
- Vary the shape of sections: a short answer with H3s (Q2), a table-led section (Q3), a table plus checklist plus mini-story (Q4), a plain explainer (Q5), a short trigger list (Q6).
- Ban list (run it as a search before handing over): delve, landscape, realm, tapestry, navigate (figurative), leverage, robust, seamless, unlock, elevate, empower, game-changer, crucial, pivotal, furthermore, moreover, "additionally" as a sentence opener, "it's important to note", "it's worth noting", "in today's", "when it comes to", "have you ever wondered", "in conclusion", "ultimately", "at the end of the day". Plus Virtina's list: ecosystem, synergy, revolutionary, cutting-edge, best-in-class, "reach out", "cheap", "solutions" as filler.
- No em dashes in any form (U+2014, `&mdash;`, `&#8212;`, `&#x2014;`). No semicolons. No exclamation marks. No reflexive groups of three in every paragraph. Sentence-case headings. Paragraphs max 3 sentences. Readability gate: keep Flesch at or above the corpus floor (publisher measures).
- Plain words: "use", "help", "set up", "check". Platform terms (tax zone, customer group, ship-to) are fine, this reader knows them.

### Voice sample 1: the Introduction (about 125 words, intended text)

> Your buyer sent a resale certificate last week. You filed it. Then their order came through with sales tax on it anyway.
>
> That's the gap this post covers. A certificate is a piece of paper, and checkout can't read it. Your store only stops charging tax when it knows, in the moment it calculates, that this buyer is exempt.
>
> We'll start with what to collect before you flag a buyer. Then we'll compare how Shopify, WooCommerce, BigCommerce and Adobe Commerce each handle it. After that, we'll test why an exempt buyer still gets taxed.
>
> Platform details are checked as of November 26, 2026. This isn't tax advice. Which buyers qualify and what paperwork a state accepts are questions for your state revenue department or CPA.

Creator additions: one scope sentence ("This covers US sales tax. VAT and reverse charge are a different job.") and nothing else. Check paragraph and sentence lengths after adding.

### Voice sample 2: opening of Q4 (about 120 words, intended text)

> **Why is your tax-exempt buyer still being charged tax?**
>
> An exempt buyer usually still gets taxed because checkout didn't recognize the account when it calculated tax. That's the whole problem, and it has a short list of causes.
>
> Start with the boring ones. Did the buyer log in, or check out as a guest? Is the account the one you flagged, or a second account someone on their team created?
>
> Hypothetical example: say you approved a buyer on Monday, and a purchasing coordinator places the order Tuesday from a different email. The flag sits on the first account. Checkout never sees it.
>
> These are hypotheses to test, not diagnoses. The table below lists each one with a safe first test.

(Creator's version of the hypothetical in the final text must live under its own H3 with the label, per Q4. The sample above shows the tone only.)

## 12. Metadata, schema, byline

- **H1:** How do you stop charging sales tax to tax-exempt B2B buyers at checkout? (71 chars)
- **Yoast SEO title:** `Tax-Exempt B2B Buyers at Checkout, by Platform | Virtina` (56 chars by hand, must be 60 or fewer and end `| Virtina`, recount by script)
- **Meta description:** `Set up tax-exempt B2B buyers on Shopify, WooCommerce, BigCommerce and Adobe Commerce, and find out why an exempt buyer is still charged tax at checkout.` (152 chars by hand, must be 150 to 160, recount by script and adjust one word if it lands off)
- **Focus keyword:** tax-exempt B2B buyers. In title, slug, H1, first 100 words (Summary) and the Q1 and Q4 H2s ("tax-exempt buyer").
- **Slug:** `tax-exempt-b2b-buyers-checkout` (subject to B2, fallback `tax-exempt-wholesale-buyers`).
- **Author:** Gigi JK, WP user 9. No invented reviewer. Bio block (Template K) copied from a live post.
- **Dates:** visible "Platform facts checked November 26, 2026". `dateModified` equals the last real revision.
- **Schema:** BlogPosting (headline, author, datePublished, dateModified, image), BreadcrumbList, FAQPage JSON-LD mirroring the 4 visible FAQs word for word. No HowTo, no Product or Service, no ratings. FAQ rich results are restricted by Google, schema is for machine readability only, promise nothing.
- **Category and tags:** publisher queries `/wp-json/wp/v2/categories` and sets an existing B2B or platform category (candidates 79 WooCommerce, 99 Shopify, 338, 415, search for a B2B eCommerce category first). 44098 once went out Uncategorized. Check before push.
- **Status:** draft only.

## 13. Gate table (manual section 17), brief stage

| Gate | Status | Notes / blocker | Owner |
|---|---|---|---|
| 1. Claims supported or qualified | PASS for brief | Register built, hedges and cuts in section 6, banned list in section 7. Creator keeps wording. Publish-day recheck B5. | Creator, publisher |
| 2. External citations resolve and support | PENDING | Two externals chosen from read sources (Texas, MTC). Confirm 200 (B4). | Publisher |
| 3. Internal links exist and relevant | PENDING | 10 links from the research list, REST-seen. Adobe URL and 200 checks outstanding (B4). | Publisher |
| 4. Case studies verified | PASS | None used, one hypothetical labelled (B6). | n/a |
| 5. Primary query answered early | PASS | Summary answers it in two sentences, Q1 restates the mechanism once without repeating the Summary wording. | Creator |
| 6. No stuffing or duplicated filler | PASS | Key Takeaways omitted, FAQ new questions only, PAA are definitions only. | Creator |
| 7. Comparisons fair, dated, scoped | PASS | Same four criteria for each platform, dated caption, "not stated" used where docs are silent. | Creator |
| 8. Technical instructions safe and version-aware | PASS for brief | Tests on staging or test mode, no live tax change without rollback, version caveats stated. | Creator |
| 9. Metadata, hierarchy, canonical, schema | PENDING | Specified in section 12, verify at push. Slug decision B2. Uniqueness re-run B1. | Publisher, orchestrator |
| 10. Brand claims, CTA, compliance approved | PENDING | No Virtina tax claims, CTA factual, tax-advice disclaimer present. Needs user approval (B8). | User |

**Status: READY FOR DRAFTING. NOT READY FOR PUBLICATION** until B1 to B8 clear. Hard stops before drafting: B1 (re-run REST sweep) and B2 (slug decision).

## 14. Creator must NOT do

- Mention ChatSKU, a competitor agency, an app or plugin vendor by name (except the official WooCommerce Tax Exempt extension, Avalara and TaxJar as tax providers in the BigCommerce and Adobe facts).
- Give tax advice, a legal conclusion, a state rule beyond the Texas and MTC items, or say a certificate is valid.
- Describe an Adobe Commerce zero-rate recipe, or any step from a doc not read.
- Present the hypothetical as a client or as the author's experience, or write "we've seen", "in our experience".
- Use promotional interlinks ("our guide"), put links in the Summary, Introduction, Conclusion, PAA or FAQ, or exceed 2 externals or 10 internals.
- Repeat the Summary answer in the Introduction, FAQ or Conclusion.
- Copy any sentence from 42393, 43876 or 40578.
- Use AI-tell words or em dashes (section 11 list), or promise rankings, snippets or AI citations.

**Locked (do not change without the orchestrator):** thesis, H1, slug (pending B2), Yoast title and meta, Format D, the 6 H2 texts and their first sentences, the platform table cells, the diagnostic table rows, the hypothetical's content, the 3 PAA and 4 FAQ questions, the link table and anchors, both externals, image scenes and alt text, the cuts in section 6, the ban lists.
**Left to the creator:** the exact Introduction wording within the sample's beats, the H3 first-line wording, sentence-level phrasing inside each section, which Q3 H3 gets the longer paragraph (keep any stretch under 300 words without a heading).
