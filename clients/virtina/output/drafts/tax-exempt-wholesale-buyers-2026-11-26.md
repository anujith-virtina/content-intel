---
title: "How do you stop charging sales tax to tax-exempt B2B buyers at checkout?"
client: virtina
date: 2026-11-26
slug: tax-exempt-wholesale-buyers
stage: draft
format: D
brief: C:\content-intel\clients\virtina\output\briefs\tax-exempt-b2b-buyers-checkout-2026-11-26.md
author: Gigi JK
word_count: 2120
headlines:
  - "How do you stop charging sales tax to tax-exempt B2B buyers at checkout?"
  - "Why your tax-exempt wholesale buyer still gets taxed, and how to fix it"
  - "Tax-exempt B2B buyers at checkout: setup by platform and a test plan"
---

# How do you stop charging sales tax to tax-exempt B2B buyers at checkout?

[FEATURED IMAGE: Ecommerce manager reviewing a signed resale certificate beside a laptop showing a B2B wholesale checkout for tax-exempt buyers | concept: Realistic documentary photo of an ecommerce manager at an office desk with a printed one-page certificate form beside a laptop showing a generic B2B wholesale checkout page. No legible text on the form or screen, no logos.]

## Summary

Checkout stops taxing a wholesale buyer only when your store recognizes that buyer as exempt when it calculates tax. On all four platforms, that means a flag on the right account, not a certificate sitting in your inbox.

Setup differs on Shopify, WooCommerce, BigCommerce and Adobe Commerce (docs checked 2026-11-26). Still taxed? Test for an identity gap first, like a guest checkout or a mismatched email.

## Introduction

Your buyer sent a resale certificate last week. You filed it. Then their order came through with sales tax on it anyway.

That's the gap this post covers. A certificate is a piece of paper, and checkout can't read it. Your store only stops charging tax when it knows, in the moment it calculates, that this buyer is exempt.

We'll start with what to collect before you flag a buyer. Then we'll compare how Shopify, WooCommerce, BigCommerce and Adobe Commerce each handle it. After that, we'll test why an exempt buyer still gets taxed.

Platform details are checked as of November 26, 2026. This isn't tax advice. Which buyers qualify and what paperwork a state accepts are questions for your state revenue department or CPA.

This covers US sales tax for resale buyers. VAT, reverse charge and nonprofit or government exemptions are different jobs.

### Table of Contents

[TOC: What has to be true for checkout to stop charging tax | What to collect before you mark a buyer exempt | How each platform handles tax-exempt buyers | Why your exempt buyer is still taxed | Keeping exemptions current | When to bring in a developer | People also ask | Conclusion | Frequently asked questions]

## What has to be true for checkout to stop charging a buyer tax?

[H2 id: what-makes-checkout-exempt]

Checkout stops charging tax when your store can tell, at the moment it calculates tax, that the buyer is exempt. That takes two jobs, and they belong to different people.

Job one is yours. You collect the certificate and decide whether to accept it.

Job two is the platform's. It recognizes the account and drops the tax.

So what does the platform actually read? Not the certificate.

The certificate is paper, and checkout can't read paper. It can read an account, a group or a location.

The platforms in this post do job two only. None of the docs checked describes matching a certificate against a state record (checked 2026-11-26). Tax providers vary, so ask yours what it does.

**Decision rule:** If checkout can't tell who the buyer is, the certificate won't change the tax.

## What should you collect before you mark a buyer exempt?

[H2 id: certificate-before-flag]

Collect the buyer's resale certificate and approve it yourself before any account gets an exempt flag. The flag doesn't judge anything. It just tells checkout to skip the tax.

The platform docs checked describe flags, not validity checks. So the approval step is on you.

### Is a sales tax permit number the same as a resale certificate?

Not in Texas. The [Texas Comptroller resale FAQ](https://comptroller.texas.gov/taxes/sales/faq/resale.php) says a permit number, or a copy of the permit, isn't a substitute for a resale certificate.

That's Texas's rule, and other states differ. Check what your own state accepts before you take a permit number alone.

### Who should approve a certificate in your store?

One named person should approve certificates, and the exempt flag gets set only after that approval. That's Virtina's view, not a legal rule. Without a name on it, approvals slide.

A registration form can collect the certificate file and hold the account as pending until someone approves it. A [WooCommerce B2B customer portal](https://virtina.com/woocommerce-b2b-customer-portal/) build includes registration and approval features like that.

**Decision rule:** If nobody owns approval, name one person before you flag a single account.

[BODY IMAGE: Small distributor owner filing a signed resale certificate into a folder while checking a wholesale customer account on a laptop | concept: Realistic documentary photo of a small distributor owner filing a printed certificate into a folder or tray while a laptop beside them shows a generic customer account record. A wall shelf of boxed goods behind. No readable text, no logos.]

## How do Shopify, WooCommerce, BigCommerce and Adobe Commerce handle tax-exempt buyers?

[H2 id: platform-exemption-setup]

Each platform stores the exemption in a different place, so you set it up differently on each one. The table uses the same four criteria for every platform. Adobe Commerce (Magento) is called Adobe Commerce from here on.

| Platform | Where the exemption lives | What the buyer must do | Main gap to check |
|---|---|---|---|
| Shopify | On the customer, under Manage tax settings, or on each company location. Source: Shopify Help Center | Check out with the same email as the customer account. The page does not say whether login is required | Location exemptions follow B2B plan access. The pages checked name no plans |
| WooCommerce | Not in the core tax settings doc, which covers tax classes. A plugin, a tax provider, or custom code on the core exempt flag. Source: WooCommerce docs and core code | Be logged in to the exempt account. A role cannot apply to a guest | The official Tax Exempt extension doc is undated and does not mention Cart and Checkout blocks |
| BigCommerce | An exempt group left out of your tax zone, or a Tax exempt code with a tax provider connected. Source: BigCommerce Support | Be signed in to an account in that group, or have the code on the record. The sign-in part is Virtina's inference | Customer groups need a plan that includes them, Growth or higher per the article. Recheck plan names |
| Adobe Commerce | Tax is customer tax class x product tax class x rate, set per customer group. Source: Adobe Experience League, 2026-10-27. Certificate handling comes from provider extensions | Sign in as a customer in the group mapped to the class, or the account the provider extension manages | The core docs checked do not describe an exempt-customer setting. Extension support varies by version |

*Checked 2026-11-26, US sales tax only, sources in each cell. "Not stated" means that source says nothing, which doesn't prove the feature is missing.*

### Shopify: customer or company location?

On Shopify, you set the exemption on the customer. For a company account, you set it on each company location.

For a customer, go to Customers, open the customer, then Manage tax settings. You'll see three choices: collect tax, don't collect tax, or collect tax unless exemptions apply.

Pick the last one and you choose exemptions from a Select exemptions list. A customer exemption takes precedence over tax overrides. The customer also has to check out with the same email as the account.

All of that comes from the Shopify Help Center tax overrides page, checked 2026-11-26.

Company accounts work per location. Tax IDs and exemptions live on each company location, and you edit them on the location page (Shopify Help Center). A "don't collect tax" option at location level was added on 2024-09-05, per the Shopify changelog.

Location exemptions are available on plans that support Shopify B2B, per the tax settings page. The FAQ below covers what that means. If you're adding wholesale to an existing store, the [Shopify B2B channel setup](https://virtina.com/b2b-on-existing-shopify-store/) covers company locations and wholesale apps.

### WooCommerce: what do you add on top of core?

On WooCommerce, the core tax settings cover tax classes and rates, so you add exemption handling on top. The WooCommerce setup doc on taxes doesn't describe exempt customers (docs checked 2026-11-26).

Core code does have an exempt flag on the customer object. It's session-based and dates to version 3.0.0. Exemption plugins build on it, so this part is developer territory.

The official Tax Exempt extension shows the usual pattern. Customers upload a certificate in My Account, and an admin approves or rejects it. You can name customers who skip the upload, exempt whole roles, and show an optional message to guests.

That doc is undated, so check the extension page for current details. Groups and roles are covered in the [WooCommerce B2B pricing setup](https://virtina.com/woocommerce-b2b-pricing-and-access-setup/).

### WooCommerce: what happens with guests and the block checkout?

A role-based exemption can't reach a guest, because a role needs a login. If you only take guest orders, role-based exemption won't help you. Some plugins may offer a claim step for guests, so check your plugin's docs.

The Tax Exempt doc checked doesn't say how it behaves with the Cart and Checkout blocks. So test on the checkout your store actually runs. Don't assume classic and block checkout behave the same.

**Decision rule:** If you take guest orders, test a guest exemption before you promise one.

### BigCommerce: customer group or tax exempt code?

On BigCommerce, your tax setup decides the method. You either build a tax-exempt customer group or set a Tax exempt code on the customer record. Source: BigCommerce Support, checked 2026-11-26.

With the basic tax method, make a tax-exempt customer group. Then set your tax zone to Only customers in these groups, and list the other groups. If the default zone's rate is above 0%, add a 0% zone too.

With an automatic tax provider, the Tax exempt code on the customer record does the work. Valid codes come from your provider, such as the Avalara or TaxJar matrices. BigCommerce says it can't give tax advice, so follow your provider's list.

Customer groups need a plan that includes them. The article says Growth or higher, so recheck plan names. Company-account context sits in [BigCommerce vs Shopify for B2B](https://virtina.com/shopify-or-bigcommerce-for-wholesale/), and group setup sits in [BigCommerce B2B Edition setup](https://virtina.com/bigcommerce-b2b-edition-setup-quick-wins/).

### Adobe Commerce: where do the core docs stop?

The core Adobe Commerce docs checked stop short of an exempt-customer setting. Tax there is a customer tax class, a product tax class and a rate, combined.

Classes attach to customer groups. Adobe's example maps a Wholesale group to a Wholesale class (Adobe Experience League, updated 2026-10-27).

Certificate handling comes from provider extensions. An Avalara listing on the Adobe Commerce Marketplace says admins can upload and manage US and Canada certificates. That's a vendor-written listing, and support is version-dependent.

So ask your developer or provider which extension handles this for your version. The wider B2B toolset is covered in [Adobe Commerce B2B features](https://virtina.com/adobe-commerce-b2b-features/).

**Decision rule:** If your platform's flag lives on an account, make sure the buyer checks out as that account.

[BODY IMAGE: Ecommerce developer at a desk setting a customer tax exemption in a store admin on a laptop with a notebook of platform notes | concept: Realistic documentary photo of an ecommerce developer at a desk with a laptop open on a store admin customer-settings screen (blurred layout, no readable text), a handwritten notebook of platform notes beside it. No logos.]

## Why is your tax-exempt buyer still being charged tax?

[H2 id: exempt-buyer-still-taxed]

An exempt buyer usually still gets taxed because checkout didn't recognize the account when it calculated tax. That's the whole problem. It has a short list of causes, and they're hypotheses to test, not diagnoses.

So where do you start? With the boring ones.

Did the buyer log in or check out as a guest? Is it the account you flagged?

### Which causes should you test first?

Row five applies if you've connected one of the [tax service providers](https://virtina.com/tax-service-compliance-providers-for-ecommerce-businesses/), because the exempt code has to reach it. Every row is a hypothesis, and each has a safe first test.

| Symptom | Likely cause (a hypothesis) | Safe first test |
|---|---|---|
| Buyer taxed, ordered as a guest | Checkout couldn't tie the order to the flagged account. A role-based exemption needs a login, Shopify wants the matching email (Shopify Help Center) | Place a test order logged out, then logged in, same cart, and compare the tax lines |
| Buyer taxed, has a second account or a different email | The flag sits on another account (Shopify email rule) | Search customers by name and email domain and see which record carries the flag |
| Shopify company buyer taxed at one address | Company exemptions are set per location, not for the whole company (Shopify companies page) | Open the company, check each location's tax settings |
| BigCommerce buyer taxed | The group isn't left out of the tax zone, or the default rate is above 0% with no 0% zone. Source: BigCommerce Support | Review the zone settings, then test with an account in the group |
| Tax provider connected, exemption ignored | The provider never received the exempt code or certificate. Hypothesis, no doc says this is common | Check the code on the customer record, then the provider's own transaction log if it has one |
| WooCommerce buyer taxed after a plugin or checkout change | The plugin may not support Cart and Checkout blocks. The docs checked don't say | Test classic and block checkout on staging before changing live tax settings |

*Hypotheses to test, not confirmed diagnoses. Sources named where a doc supports the cause.*

### Hypothetical example: approved Monday, taxed Tuesday

This store is made up for illustration. It is not a Virtina client. Say you run a distributor, and on Monday you approve a buyer's resale certificate and flag their account.

On Tuesday, a purchasing coordinator on the buyer's team places an order from a different email. Checkout sees a new customer. The flag sits on the first account, so checkout never sees it.

The order lands with tax on it, and you get the email nobody enjoys. Your rates were fine. The identity was wrong.

### What should a tax-exempt test order check?

Run these on staging or in test mode, never by changing live tax settings first. This is Virtina's checklist, and you choose how many orders to run.

- A test buyer is flagged exempt, with a test certificate on file.
- An order placed logged in shows a zero tax line.
- The same cart as a guest shows what you expect.
- The same cart from a different email shows what you expect.
- An order to a second ship-to address or company location shows what you expect.
- A staff-placed order works, if your reps place orders for buyers.
- The order record and invoice show the tax line and point to the certificate on file.
- A normal retail account still gets taxed.
- Remove the flag and retest, so you know the flag is what changed the tax.

**Decision rule:** If a test order still shows tax, fix who checkout thinks the buyer is. Then look at rates.

[BODY IMAGE: Ecommerce manager frowning at a test checkout on a laptop where a tax-exempt B2B buyer account is still charged sales tax | concept: Realistic documentary photo of an ecommerce manager frowning at a laptop test checkout where a highlighted tax line stands out (no readable number), a printed order sheet beside the laptop. No logos, no legible prices.]

## How do you keep exemptions from going stale?

[H2 id: keep-exemptions-current]

Give every exempt account a review date, and remove the flag if the certificate lapses. A flag with no review date stays on forever, whether or not the paperwork behind it does.

### When does a certificate expire?

Some states require renewal, so a certificate can lapse. The [Multistate Tax Commission certificate FAQ](https://www.mtc.gov/resources/faq-uniform-sales-and-use-tax-certificate/) explains how its uniform certificate works.

The docs checked don't say whether any of the four platforms removes a flag when a certificate expires. So plan on catching lapses yourself.

### How long do you keep the certificate?

Texas says to keep an accepted certificate for four years. That's one state's rule, and other states differ. Ask your state revenue department how long yours wants records.

### Where should the exemption record live?

Keep the certificate file, approval date, approver and expiry on the account. That's Virtina's view, and it gives you an audit trail if a buyer's tax status is ever questioned.

If your ERP already holds exempt status, sync it instead of keying it twice. Planning a [WooCommerce ERP integration](https://virtina.com/woocommerce-erp-integration/) covers how that kind of sync is set up.

**Decision rule:** If you can't say when a buyer's certificate lapses, add the date today.

## When should you bring in a developer?

[H2 id: when-to-hire-developer]

Call a developer in when exemptions depend on your ERP, several ship-to states, or company accounts with many locations. That's Virtina's view. These are the triggers:

- A tax provider that must receive customer codes.
- Exempt status that must sync from an ERP.
- Guest or staff-placed orders that need exemption.
- A custom approval flow for certificates.
- A plugin that doesn't fit your checkout.

Virtina does B2B builds, integrations and custom plugin development. That work sits under [B2B eCommerce development](https://virtina.com/b2b-ecommerce-development/), and the WooCommerce side sits under [WooCommerce development services](https://virtina.com/platforms/woocommerce-development-services/).

**Decision rule:** If exemptions cross your ERP, several states and many locations, get a developer review. Do it before you promise buyers anything.

## People Also Ask

### What is a resale certificate?

A resale certificate is a form a buyer gives a seller to say the goods are bought to resell. That way the seller doesn't collect sales tax on that sale. Rules and forms vary by state.

### What is a blanket resale certificate?

A blanket resale certificate is one certificate that can cover repeat purchases from the same seller. Texas, for example, allows one when a buyer purchases exclusively for resale. Ask your state whether it does.

### What is a customer tax class?

A customer tax class is a label on a customer group. Tax rules combine it with the product's tax class and a rate to decide the tax. Adobe's docs use Wholesale as an example class.

## Conclusion

A certificate is paper, and checkout reads accounts. So flag the right account. Then test the way your buyer really orders: as a guest, from a second email, to a second address.

Put a review date on every exempt account, so a lapsed certificate doesn't keep a flag alive. If exemptions touch your ERP or several states, get a developer to review your checkout flow next.

## Frequently asked questions

### Do I need a separate certificate for each state a buyer ships to?

Ask each ship-to state's revenue department, because the rules vary by state. The Multistate Tax Commission offers a uniform certificate, but it says it can't guarantee any state will accept it. Your CPA can help you set your acceptance rules.

### Does tax exemption work on draft or staff-created orders?

The docs checked don't say, on any of the four platforms. Create one for a test buyer and read the tax line before you rely on it. If your reps place orders for buyers, make that test part of your setup.

### Do I need Shopify Plus to exempt a B2B company?

Probably not, but confirm it in your admin, because that's Virtina's reading, not Shopify's statement. Shopify's tax settings page says location exemptions are available on plans that support Shopify B2B. A 2026-04-02 changelog put core B2B on Basic, Grow, Advanced and Plus, so those likely qualify.

### Who decides if a certificate is good, you or the state?

You decide whether to accept it, and the state decides whether it's valid, per the Multistate Tax Commission's FAQ. That's why intake matters. It's also a question for your CPA, not this post.

<!-- BUILD NOTES
- Author: Gigi JK (WP user 9). No ChatSKU, no competitor agency, no plugin recommendation (only the official WooCommerce Tax Exempt extension, Avalara and TaxJar as providers, per brief).
- Meta title: Tax-Exempt B2B Buyers at Checkout, by Platform | Virtina (56 chars)
- Meta description: Set up tax-exempt B2B buyers on Shopify, WooCommerce, BigCommerce and Adobe Commerce, and find out why an exempt buyer is still charged tax at checkout. (152 chars by hand, recount by script)
- Focus keyword: tax-exempt B2B buyers. Slug: tax-exempt-wholesale-buyers
- Alt texts: clients/virtina/output/research/tax_exempt_alts.json (keys featured, body1, body2, body3).
- Internal links (10, all body): /woocommerce-b2b-customer-portal/, /b2b-on-existing-shopify-store/, /woocommerce-b2b-pricing-and-access-setup/, /shopify-or-bigcommerce-for-wholesale/, /bigcommerce-b2b-edition-setup-quick-wins/, /adobe-commerce-b2b-features/ (URL to confirm, alt post 38095 slug a-comprehensive-guide-to-adobe-commerce-b2b-features), /tax-service-compliance-providers-for-ecommerce-businesses/, /woocommerce-erp-integration/, /b2b-ecommerce-development/, /platforms/woocommerce-development-services/. Publisher confirms each 200 with redirects off.
- External links (2): Texas Comptroller resale FAQ, Multistate Tax Commission certificate FAQ. Publisher confirms both resolve.
- FAQ: 4 questions, mirrored word for word in FAQPage JSON-LD.
- Deviations from the brief for editor review: (1) Q1 uses a Decision rule line plus short two-sentence paragraphs. (2) Q3 intro says Adobe Commerce (Magento) is called Adobe Commerce from here on. (3) Added "That doc is undated" and "Texas says to keep... four years" as plain-text lines per the brief. (4) The focus keyword phrase "tax-exempt B2B buyers" is not in the locked Summary wording, only in H1, so the first-100-words placement is not met without changing locked text.
- Publish-day recheck (B5): Shopify tax labels, BigCommerce plan wording, WooCommerce Tax Exempt page, Texas and MTC pages.
-->
