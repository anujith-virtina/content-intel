---
title: Brief, refresh of Virtina post 17014 (WordPress for eCommerce security, 2026)
client: virtina
date: 2026-11-06
topic: Full rewrite of "WordPress for eCommerce: Security Enhancements in 2020" into a 2026 layers-and-gaps piece
audience: B2B and B2C ecommerce leaders and store owners running WordPress and WooCommerce (non-developers who approve security spend, plus the developer who executes it)
stage: brief
slug: wordpress-for-ecommerce-security-enhancements-in-2020
research: clients/virtina/output/research/wordpress-ecommerce-security-refresh-2026-11-06.md ; clients/virtina/output/research/wordpress-ecommerce-security-refresh-2026-11-06-addendum.md
backup: clients/virtina/output/research/wp-security-2020-backup-2026-11-06.json
---

# Brief: WordPress ecommerce security in 2026

Post 17014 is LIVE (status publish, author 25, published 2020-04-03, featured media 17020, Yoast focus keyword "wordpress security"). This is an in-place refresh. The slug does not change, even though it ends in "2020". Same handling as the Magento checkout refresh (31492).

## 1. Format choice (MUST-FOLLOW section 11)

1. **Chosen: Format E, contrarian thesis.**
2. **Reason (one sentence):** the standard advice (update, add 2FA, install a firewall) is exactly the "conventional wisdom" Format E is built to set up and then dismantle with evidence, and it keeps this post from becoming a second tip list.
3. **Recency check.** `published-posts-inventory.md` is stale (last_updated 2026-09-09), so the recent formats come from the briefs folder and memory: 43876 A, 43857 C, 43863 B, 43805 D, 43764 D, 43845 B, 43758 C, 43753 E, 31492 refresh D. Count: A 1, B 2, C 2, D 3, E 1.
4. **Overused and skipped:** Format D (3 of the last 10; the research suggested D, but a third D hits the ceiling). B and C skipped (2 each, and neither fits). A skipped (43876 is A and is a sibling-timing risk; A is also the default the old post used). F skipped: no verified Virtina hardening case exists.
5. **Caveat for the orchestrator.** 43728 and 43507 were never format-checked. E would only reach 3 if both are E, which is very unlikely. The publisher should confirm when it refreshes the inventory.
6. **Format E obligations.** Sections 1 and 2 state and credit the conventional view, then each later section shows one specific thing a layer leaves open. PAA carries the pushback questions. Decision content (a layers table, a routine) is embedded, but it is not the spine.

## 2. Thesis

> Updating, switching on 2FA and installing a firewall are each correct and none is enough: in 2025 and 2026 the damage came through the gap each one leaves, a patch that did not exist yet, a trusted update that was the attack, a login that was never the way in, a request filter that cannot see the shopper's browser.

## 3. Why this angle, why now, why Virtina

- **Why this angle.** Ranking pages are vendor tip lists or scary percentages. None says plainly what each layer does NOT cover, none treats the trusted-update channel as the attack, and few raise checkout script skimming for WooCommerce. Post 27691 (/woocommerce-security/) already owns the 21-tip checklist, so a second list would cannibalise it.
- **Why now.** 2025 set a vulnerability record per Patchstack, WordPress 7.1.4 (2026-10-28) is the fourth security release in about six weeks, WooCommerce 11.2.2 (2026-11-04) is a security release, and the 2020 post's advice (PHP 7 target, security question at login, name two plugin brands) is outdated or against current NIST direction.
- **Why Virtina.** Virtina runs WooCommerce and WordPress stores and sells WordPress maintenance. The post is honest about what layers miss, then describes only what the service pages actually say. No invented hardening case.

## 4. Audience

Ecommerce owners and heads of digital on WordPress and WooCommerce. They know plugins, a host and a payment gateway. They do not know vulnerability classes. Gloss each term once (broken access control, virtual patching, skimmer, supply chain). Developers should find the table and routine useful. They hate fear selling and vendor pitches. They want to know what to do on Monday.

## 5. Metadata

| Field | Value |
|---|---|
| Title (WP title) | WordPress ecommerce security in 2026: what updates, 2FA and a firewall each leave open |
| H1 | Same as title |
| Slug | `wordpress-for-ecommerce-security-enhancements-in-2020` (UNCHANGED, do not alter) |
| Meta title | `WordPress Ecommerce Security in 2026 | Virtina` (46 chars, ends ` | Virtina`, under 60) |
| Meta description | Updates, 2FA and a firewall each leave a gap in a WordPress store. See what each layer misses in 2026, with a layers table, a routine and a hack checklist. (155 chars, creator recounts after any edit, stay 150 to 160 per section 8) |
| Focus keyword | wordpress security (unchanged from the live post) |
| Author | The orchestrator decides. Prior refreshes used Gigi JK (WP user id 9) by user instruction. Do NOT invent a name. Do not print a fictional byline or expert quote. Bio paragraph (Template K) written fresh, brand voice "we" is acceptable. |
| Categories | Keep the live post's existing categories [128,234,82,287,183,79,124] unless the publisher finds one off-topic. |
| Updated line | "Updated 6 November 2026" |
| Featured media | New upload, real ID. Do not reuse 17020. |
| Status | Post is `publish`. See section 16 warnings. |

## 6. Format, length, standards

- Format E inside the standard frame (H1, featured image, Summary, Introduction, TOC, body, PAA, Conclusion, FAQ, author bio).
- **Word band 2,800 to 3,400 words total**, excluding table cell text. Section budgets below add to about 3,300. If over, cut H2-6 and H2-7 first.
- Section 4b: max 3 sentences per paragraph, max 20 words per sentence, answer first in every H2, an H3 in every H2 over 200 words, 6+ H3 (plan has 14), descriptive H3 text.
- **Answer first, 2 lines.** The Summary opens with the answer in two lines.
- All body H2s are questions. Structural labels stay verbatim: Summary, Introduction, People also ask, Conclusion, FAQ.
- Prose over bullets. Bullets only where genuinely list-shaped: the cadence list (H2-6) and the incident steps (H2-7, numbered). Everything else prose. One table (Template N).
- No semicolons (voice.md), no exclamation marks, no em dashes in any of the four forms, no banned words (leverage, landscape, ecosystem, delve, navigate as a verb, "in conclusion", "it's important to note").

## 7. Outline

Every item in the 7 audit-sheet requirements is assigned. Mapping is in section 8.

### Byline row
Author (orchestrator confirms), category, "Updated 6 November 2026".

### Summary (Template A, id `summary`), about 80 words
Line 1: "Updates, two-factor login and a firewall are each necessary for a WordPress store, and none of them is enough alone."
Line 2: "Each one leaves a specific gap open: unpatched flaws, trusted updates that turn hostile, logins that were never the way in, and scripts running in the shopper's browser."
Then one sentence on what the post gives: a layers table, a minimum routine, and a first-hour checklist after a hack. Stat allowed here: none. (Keep stats out of the Summary.)

### Introduction (Template B, id `introduction`), about 150 words
- State that this replaces the 2020 article and why: the 2020 advice was one list, 2026 needs a map of gaps.
- Date stamp: "Versions and figures are as of 6 November 2026." Say the post is not a 21-tip checklist. No link in the Introduction.
- One stat allowed: Patchstack 11,334 new vulnerabilities in 2025 (see section 9). Optional, prefer to hold it for H2-1.

### TOC (H3, Template C)

### H2-1 (id `why-is-update-2fa-firewall-still-the-standard-advice`): Why is "update, add 2FA, install a firewall" still the standard advice? (about 350 words, includes the illustrative scene)
- **Audit item 1 (current threats, current versions) lives here and in H2-2.**
- Direct answer first: "It is still the standard advice because each step closes a real door, and the 2020 version of this post said much the same."
- H3: What has changed since the 2020 version? Patchstack (2025 data, page dated 25 Feb 2026): 11,334 new vulnerabilities in 2025, up 42% on 2024. 91% in plugins, 9% in themes, 6 in core, all low priority. So the risk is the plugin layer and how you run it, not WordPress core. State "as far as published data shows", not "core is secure". Imperva 2025 Bad Bot Report (April 2025, 2024 data): automated traffic was 51% of web traffic and bad bots 37%, and account takeover attacks rose 40%. Label "vendor data, not WordPress-specific". Say plainly that no WooCommerce-specific credential stuffing rate was found. Name the current threats in prose: bot logins, plugin vulnerabilities, supply-chain compromise of plugins (from OWASP Top 10:2025, A01 Broken Access Control and A03 Software Supply Chain Failures, plain text).
- H3: Illustrative scene: a store that did all three things. Clearly labelled in bold first words "Illustrative example, not a client case." About 120 words. Plot: a mid-size WooCommerce shop updates every month, requires app-based 2FA for admins, and runs a firewall plugin. Three different things still go wrong over a year, one per layer (a form plugin's fix is not yet released on the day a flaw is disclosed; a plugin the owner trusted changes hands and ships a bad update; a script is added to the checkout page and runs in the shopper's browser). No numbers, no brand names, no outcome percentages, no claim it happened. Tone: plausible, not dramatic. Do not use the words "we saw" or "a client".
- Link (one, after the scene, in a sentence about stores built on WordPress): anchor `WordPress services` to https://virtina.com/wordpress/ .

### H2-2 (id `what-do-updates-leave-open`): What do updates leave open? (about 380 words, includes IMAGE 1)
- Direct answer first: "Updates leave open every flaw that has no patch yet, and every update that is itself the attack."
- H3: What if there is no patch to install? Patchstack: 46% of vulnerabilities had no patch at disclosure. Weighted median time to first exploit is 5 hours for heavily exploited flaws, and about half of high-impact flaws are exploited within 24 hours. Wording: "Patchstack reports", "heavily exploited vulnerabilities", never "all".
- H3: What happens when the update is the attack? Three documented incidents, one or two sentences each, attributed, no counts:
  - Gravity Forms, July 2025: Patchstack reported malware in manual downloads and Composer installs, not in automatic updates, and said the spread did not look widespread. No version numbers (reports conflict).
  - Essential Plugin portfolio, planted 2025-08-08 and activated April 2026: per the hosting operator who did the forensics (single source, say so), a buyer acquired the plugins, added a backdoor, and WordPress.org closed the plugins on 2026-04-07. No install counts.
  - Smart Slider 3 Pro, April 2026: The Hacker News reported, citing Patchstack and the vendor, that a malicious Pro build was pushed for about six hours and then pulled. Say "reported". No CVE number.
  - Takeaway sentence: patch fast, but watch who owns a plugin and keep a restore point.
- H3: Should you turn on auto-updates? Facts from developer.wordpress.org: minor core updates are on by default, plugin and theme auto-updates are off by default (the toggle arrived in WordPress 5.5, 2020) except API-flagged critical patches. Honest guidance, labelled Virtina's view: auto-update core minor releases and small low-risk plugins, test checkout-critical plugins on staging first, and check with your host because hosts can override. Do not write "turn on auto-updates for everything".
- Current versions line (as of 6 November 2026, plain statement): WordPress 7.1.4 (28 Oct, 12 vulnerability fixes plus a certificate update) and WooCommerce 11.2.2 (4 Nov, a security release). PHP 8.2 loses security support on 31 Dec 2026 (php.net, checked 6 Nov 2026). Expect this line to age: date-stamp it.
- IMAGE 1 after the first paragraph.
- Link: anchor `WooCommerce bug guide` to https://virtina.com/woocommerce-bug-fix-guide/ , in a sentence that a security plugin or an update can break checkout (the guide mentions a security plugin can block gateway traffic).

### H2-3 (id `what-does-two-factor-login-leave-open`): What does two-factor login leave open? (about 300 words)
- **Audit item 2 (2FA and passkeys) lives here.**
- Direct answer first: "Two-factor login leaves open every attack that never touches the login page."
- H3: What does a second factor stop, and what does it miss? It stops stolen or guessed passwords and account takeover on admin and developer accounts. It does not stop a plugin flaw that skips login (Patchstack: Broken Access Control is the most exploited class), or malware already planted. App-based codes beat email codes (Virtina's view).
- H3: Are passkeys available in WordPress yet? Honest status as of 6 Nov 2026: "as far as the release announcements and plugin pages show, core has no built-in 2FA or passkey login." The Two Factor plugin (version 0.17.0, 100,000+ active installs, tested to 7.1.4) offers app codes, email codes and backup codes. Passkeys come from a separate add-on with a single maintainer and 2,000+ installs, so say that. Do not call either an official core feature. Do not name any security-suite product.
- H3 or one paragraph: What about password rules? NIST SP 800-63B-4 says no forced symbol rules and no periodic forced rotation, and passwords alone are not phishing-resistant. Present it as the reference standard, not a legal duty. WordPress 6.8 moved to bcrypt hashing, which makes stolen hashes harder to crack and does nothing against phishing or a bad plugin.
- Optional single stat: Verizon DBIR 2026 summary page, 31% of breaches begin with exploiting a vulnerability. Use only if wording is "per Verizon's 2026 summary page" and the report itself is not described. Skip if the section runs long.

### H2-4 (id `what-does-a-firewall-leave-open`): What does a firewall leave open? (about 300 words)
- Direct answer first: "A firewall leaves open attacks it cannot recognise and attacks that run in the shopper's browser instead of on your server."
- H3: How well do firewalls do in tests? Patchstack's tests: host-level defenses blocked 12% of WordPress-specific exploit attacks in one study and 26% of total attacks in another. State "Patchstack's tests, not a universal rate". Host WAFs did "somewhat better" than vendor suites in the second study. Conclusion in the text: keep the firewall, ask what it blocks and who updates its rules. Do not write "firewalls do not work".
- H3: Why can a skimmer slip past a firewall? Sansec (14 May 2026): the FunnelKit checkout plugin flaw (versions before 3.15.0.3, more than 40,000 WooCommerce stores, CVSS 8.7) let an unauthenticated attacker inject JavaScript on every checkout page via an External Scripts setting, disguised as a Google Tag Manager loader. A fix shipped within 36 hours. The code ran in the shopper's browser, which a server-side filter does not see (Virtina's reasoning, label it). Sansec sells monitoring: note "a security firm's forensic report". PCI: say "the payment-page script requirements that became mandatory on 31 March 2025", NO requirement numbers, and do not say whether a hosted-payment-field merchant is in scope.
- Link: anchor `payment gateway integration` to https://virtina.com/woocommerce-payment-gateway-integration/ , in a sentence that hosted payment fields keep card data off your server (per that page, "usually keeps a store in the simplest PCI self-assessment scope"), but do not remove script risk on the page around the frame.

### H2-5 (id `which-security-layers-cover-which-gaps`): Which security layers cover which gaps? (about 380 words plus TABLE, includes IMAGE 2)
- **Audit item 3 (checklist or table of layers) lives here.**
- Direct answer first: "No single layer covers every gap, so match each layer to the gap it closes and name an owner for each."
- TABLE 1 (Template N, caption "Virtina's view, built from Patchstack, Sansec, WordPress.org and WooCommerce documentation checked 6 November 2026"). Columns: Security layer | What it protects | What it leaves open | Who owns it. 10 rows only: Updates (and PHP); Auto-updates; 2FA or passkeys; Password manager and bcrypt; Firewall (host, plugin or edge); Malware and integrity scanning; Backups with tested restores; Least-privilege roles and file permissions; Payment-page script control and hosted payment fields; Plugin vetting and removal. Cell content from research section 4. Cells marked "Virtina's view" where the claim is logic, not a cited figure (research marks these (L)). "Who owns it" is Virtina judgement: store owner, developer, host, or maintenance partner.
- H3: Why is scanning not prevention? Scanners find files changed or planted after the fact, and WordPress.org advises using both application-level and remote scanners because none catches everything. Paraphrase.
- Two optional sentences: the Magento counterpart exists. Link: anchor `Magento security tips` to https://virtina.com/magento-security-tips/ .
- IMAGE 2 before the table.
- Link: anchor `WooCommerce security tips` to https://virtina.com/woocommerce-security/ , in a sentence that a longer step-by-step tip checklist for WooCommerce already exists and this article is not repeating it. Do not call it "our". Do not copy any of its 21 tips as an H3.

### H2-6 (id `what-is-the-minimum-security-routine-for-a-store`): What is the minimum security routine for a WordPress store? (about 300 words, includes IMAGE 3)
- **Audit item 2 (best practice: backups with tested restores, least privilege, auto-updates, malware scanning) is completed here. Item 1 cadence too.**
- Direct answer first: "The minimum routine is a security-update check within days, a monthly full update on staging, tested restores, and a quarterly access review."
- H3: How do backups and a tested restore fit in? WordPress.org (developer.wordpress.org backup page): database plus files, offsite copies, keep several recent versions, weekly for small sites and daily for busy ones. Test-restore advice is Virtina's, not WordPress.org's: say "a backup you have never restored is a guess" in new words and attribute to Virtina's maintenance practice. The Essential Plugin forensics used daily offsite backups to find the 7-hour infection window (per the same operator): one sentence only.
- H3: What does least privilege mean for a store? Verified: DISALLOW_FILE_EDIT stops dashboard file editing, and the database user needs only normal read-write rights (can break schema updates). Role advice (Administrator vs Shop manager vs Editor) is NOT in the fetched docs: write it as "Virtina's view" and keep it to two sentences, or check WooCommerce docs first.
- Cadence list (the one genuinely list-shaped item): Template F bullets, five items at most: security updates within days after a staging check; full plugin updates at least monthly; restore test each quarter; access and role review each quarter; scan weekly and watch for plugin ownership changes. Mark it "Virtina's suggested cadence, not a standard".
- IMAGE 3 after the opening paragraph.
- Link: anchor `post-migration security` to https://virtina.com/secure-your-woocommerce-site-post-migration/ , in a sentence that moves are when access and backups are most often left loose.

### H2-7 (id `what-should-you-do-in-the-first-hour-after-a-hack`): What should you do in the first hour after a hack? (about 260 words)
- Direct answer first: "In the first hour, document what you see, scan, tell your host and processor, and sign every user out."
- Numbered list (genuinely sequential, Template F numbered variant or ordered list styled per templates), 7 steps, condensed and paraphrased from the WordPress.org "My site was hacked" FAQ (cite it as the one external link, plain wording, no more than a 15-word quote): note what you see and when with time zone; scan with application-level and remote scanners; check with your host; strengthen access and force password resets, replace secret keys to sign everyone out; back up the infected state for reference; remove infection and then update; work out how it got in.
- H3: What is different for a store? Labelled Virtina's view (not in the WordPress.org page): look at the checkout for scripts you did not add (FunnelKit remediation: review the External Scripts setting), contact your payment processor, review admin users. For legal notification duties say only "ask counsel, because the rules vary by state". Say nothing about paying hackers.
- Link: anchor `WooCommerce bug-fix service` to https://virtina.com/ai-powered-woocommerce-bug-fix/ , in a sentence that a clean store may still need checkout repairs after cleanup. Not a hack-recovery claim: that page has no malware wording.

### H2-8 (id `what-does-virtina-do-for-wordpress-store-security`): What does Virtina do for WordPress store security? (about 230 words)
- **Audit items 5 and 7 live here.**
- Direct answer first: "Virtina's WordPress maintenance covers updates, security checks and backups, and the current package details say exactly what each plan includes."
- H3: What does the maintenance service include? Built ONLY from page wording on /wordpress-support-maintenance/ and /website-maintenance/ (paraphrase, quotes under 15 words): regular updates of plugins, core and themes (at least once a month, per the FAQ); security updates treated as the highest priority; security scans and malware scan and removal listed in the package table; uptime monitoring; testing updates in staging with a rollback plan; verifying backups with restore tests; patches applied on schedule and access reviewed. One link each, in different sentences: anchor `WordPress support and maintenance` to https://virtina.com/wordpress-support-maintenance/ (the primary service link), anchor `ecommerce website maintenance` to https://virtina.com/website-maintenance/ .
- **Page inconsistencies (do NOT resolve in the post by guessing):** the maintenance page says daily backups in the FAQ but once a week for cloud backup in the package table, lists malware scan and removal as included but also says emergency troubleshooting is extra, and has unfilled placeholders. So: NO backup frequency for Virtina, NO "free cleanup", NO price, NO uptime SLA, NO response-time promise. Sentence to use: "See the current package details for backup frequency and what a cleanup covers."
- H3: What if you inherit a store with unknown security? Short, one or two sentences: a takeover starts with an inventory of plugins, users and backups. Link: anchor `ecommerce store takeover` to https://virtina.com/ecommerce-store-takeover/ , only in a sentence about taking over an existing store. Do not say it includes hack cleanup (the page has none).
- Do NOT say "certified" unless it is the exact phrase from the page ("Certified WooExperts"). Do not state "1,000+ clients" in this section: not a security result.

### People also ask (Template H, id `people-also-ask`), 3 questions (pushback), 2 to 3 sentences each, no links
1. How do hackers usually get into a WordPress store? (plugins hold 91% of 2025 vulnerabilities per Patchstack; Broken Access Control is the most exploited class)
2. Can two-factor login stop a store hack? (only attacks on the login; see H2-3)
3. How fast do attackers exploit new plugin flaws? (5 hours median for heavily exploited flaws per Patchstack, about half of high-impact ones within 24 hours)

### Conclusion (Template I, id `conclusion`, white text on #00d5c0), about 110 words
Two short paragraphs. Restate: each layer closes one door, name the gap each leaves, and own each gap. Soft close inviting contact ("talk to us" or "contact"), no "reach out", no link, no stat.

### FAQ (Template J, id `faq`), 8 Q&As after the Conclusion, H2 "Frequently asked questions" (about 450 words, no links)
**Audit item 6 lives here.**
1. How often should I update WordPress plugins? (Security releases as soon as possible after a staging check; non-security updates at least monthly. Evidence: Patchstack 5 hours and 24 hours, WordPress 7.1 had four security releases in about six weeks. Mark the cadence as Virtina's recommendation.)
2. What should I do if my WordPress store is hacked? (Short: document, scan, tell host and processor, force sign-out, restore from a clean backup, then find the cause. Point to H2-7 without a link.)
3. Do I need a firewall plugin if my host has one? (Yes, layers overlap but are not equal; ask what the host WAF blocks and who updates its rules. Hedged, from Patchstack tests.)
4. Are free plugins less safe than paid ones? (Price is not a safety signal: Patchstack found premium components had three times more Known Exploited Vulnerabilities and 76% exploitable.)
5. Is WordPress itself secure enough for ecommerce? (Patchstack: 6 core vulnerabilities in 2025, low priority, against 11,334 total. The risk is the plugin layer and operations. Core still ships frequent security releases, so keep it updated.)
6. Should I switch on passkeys? (Honest status from H2-3: add-on, small install base, fine for admins who use a device with a platform authenticator, app codes are the safer default today. Hedged.)
7. Do automatic updates break my checkout? (They can. Stage first, keep a rollback plan, per the maintenance page wording.)
8. What does a WordPress security-maintenance plan include? (Answer only from section H2-8 wording, point to "current package details", no price.)

### Author bio (Template K)
Fresh sentence. Do not copy the 43876 or 31492 bio. Do NOT use the sentence that names WooCommerce, Magento, BigCommerce and Shopify together (memory: trips the 8-gram gate).

## 8. The 7 audit requirements mapped to sections

| # | Requirement | Where it is delivered |
|---|---|---|
| 1 | Rewrite for the current year: bot attacks, plugin vulnerabilities, supply chain, current WordPress and WooCommerce versions | H2-1 (threats, Patchstack, Imperva, OWASP), H2-2 (supply-chain incidents, versions line, PHP) |
| 2 | Current best practice: 2FA, passkeys, WAF, malware scanning, backups with tested restores, least-privilege roles, auto-updates | H2-3 (2FA, passkeys, NIST), H2-4 (WAF), H2-5 (scanning), H2-6 (backups, tested restore, least privilege), H2-2 (auto-updates) |
| 3 | Checklist or table of security layers and what each protects | H2-5 TABLE 1 (10 rows, with a "leaves open" column) plus H2-6 cadence list |
| 4 | URL decision: KEEP slug, change title, H1, meta | Section 5 (slug unchanged, new title, H1 and Yoast) |
| 5 | Real Virtina examples: none verified, do not invent | H2-1 labelled illustrative scene, H2-8 "what Virtina does" from page wording only |
| 6 | FAQ with FAQPage-style Q&A | FAQ, 8 Q&As; PAA 3 questions |
| 7 | Link to /wordpress-support-maintenance/ plus 2-3 verified pages | Link plan, section 11 (primary link in H2-8, 9 other verified pages in body) |

## 9. Stats and sources: allowed list, where each goes

**Rule:** only these figures. Each carries source, date and the exact attribution. Quotes under 15 words, otherwise paraphrase. State the year the data covers.

| Stat or fact | Exact attribution | Goes in |
|---|---|---|
| 11,334 new vulnerabilities in the WordPress ecosystem in 2025, up 42% on 2024 | Patchstack, State of WordPress Security in 2026 (page dated 25 Feb 2026, 2025 data). Do NOT give the 2024 base figure (7,966), secondary only | H2-1 |
| 91% in plugins, 9% in themes, 6 in core (low priority) | Patchstack, same report | H2-1, FAQ 5, PAA 1 |
| 46% had no patch at disclosure | Patchstack, same report | H2-2 |
| Weighted median 5 hours to first exploit (heavily exploited flaws); about half of high-impact flaws exploited within 24 hours | Patchstack, same report | H2-2, PAA 3, FAQ 1 |
| Broken Access Control is the most exploited class | Patchstack, same report. Optional pair: OWASP Top 10:2025 lists it as A01 | H2-3, PAA 1 |
| Host-level defenses blocked 12% of WordPress-specific exploit attacks (study one) and 26% of total attacks (study two) | "In Patchstack's tests." No universal rate | H2-4 |
| Premium components: 76% of their vulnerabilities exploitable, three times more Known Exploited Vulnerabilities than free | Patchstack, same report | FAQ 4 |
| Automated traffic 51% of web traffic in 2024, bad bots 37%, account takeover attacks up 40% | Imperva 2025 Bad Bot Report, published 15 April 2025, 2024 data. Vendor data, not WordPress-specific | H2-1 |
| 31% of breaches begin with vulnerability exploitation | Optional. "Verizon's 2026 DBIR summary page". Never the 2025 figures | H2-3 (optional) |
| FunnelKit: versions before 3.15.0.3, more than 40,000 WooCommerce stores, CVSS 8.7, fix within 36 hours | Sansec, published 14 May 2026 | H2-4 |
| Gravity Forms, Essential Plugin, Smart Slider incidents (no counts, no versions, no CVE) | Patchstack (11 Jul 2025), Anchor Host operator write-up (single source, say so), The Hacker News (10 Apr 2026, relay) | H2-2 |
| WordPress 7.1.4 (28 Oct 2026, 12 vulnerability fixes plus a certificate update), 7.1 had four security releases in about six weeks; WooCommerce 11.2.2 (4 Nov 2026) | wordpress.org news and developer.woocommerce.com | H2-2, FAQ 1 |
| PHP 8.2 security support ends 31 Dec 2026 | php.net supported versions, checked 6 Nov 2026 | H2-2 |
| Two Factor plugin 0.17.0, 100,000+ active installs; WebAuthn add-on 2,000+ installs, single maintainer | wordpress.org plugin pages, checked 6 Nov 2026 | H2-3 |
| NIST SP 800-63B-4: no forced rotation, no composition rules, passwords not phishing-resistant | NIST page timestamped 26 Aug 2025. Say "reference standard", not a legal duty | H2-3 |
| WordPress 6.8 bcrypt | make.wordpress.org/core, 17 Feb 2025 | H2-3 |

**Cut and must NOT appear:** every Wordfence figure and incident (Q4 2025, Q2 2026, 2024 annual, Social Warfare, ShapedPlugin, PRISM), every Sucuri figure, Verizon 2025 figures (22%, 20%, 88%), the Verizon 48% ransomware figure, PCI requirement numbers 6.4.3 and 11.6.1, CISA, Google Search Central pages, FIDO's 53%/36%/48% and its "99.99%" type figures, the Patchstack 2024 base (7,966), Essential Plugin install counts, the Smart Slider CVE, the FunnelKit "3 of 1,300" figure, the 2020 post's 41% and 57% PHP figures, the 29% / 5 million / 99% figures in 27691, any "6.4 billion brute force" figure, any claim about the cost of a breach, any Virtina security result, any claim of daily backups or free cleanup.

## 10. Content for the old-claim cleanup (retire or correct)

The creator must not carry over: "WordPress core is entirely secure", RFI as the most common threat, "always opt for dedicated servers", the SSL price, "add a security question to login", removing the WordPress version, the Google Authenticator product name, the "WordFence & Sucuri are the best gatekeepers" line, "Auto Update promptly updates you", the DDoS "otherwise harmless" line, PCI "encrypts" wording, and "pay the hackers". The old post's three internal links (`/wordpress-development`, the social-media risk post, the WordPress 5.4 post) are dropped.

## 11. Link plan

**Internal (10 links, body sections only, none in Summary, Introduction, Conclusion, PAA or FAQ). Anchors are clean noun phrases of 2 to 5 words, unique, no leading article, no gerund, no "our".** Each URL was reported 200 by the orchestrator. Re-check with redirects NOT followed immediately before the PUT. Use no-slash-free canonical forms exactly as listed.

| # | Section | Anchor | URL | Sentence role |
|---|---|---|---|---|
| 1 | H2-1 | WordPress services | https://virtina.com/wordpress/ | stores built on WordPress. NOT /wordpress-development (301) |
| 2 | H2-2 | WooCommerce bug guide | https://virtina.com/woocommerce-bug-fix-guide/ | updates or a security plugin breaking checkout |
| 3 | H2-4 | payment gateway integration | https://virtina.com/woocommerce-payment-gateway-integration/ | hosted payment fields and PCI scope |
| 4 | H2-5 | Magento security tips | https://virtina.com/magento-security-tips/ | Magento counterpart |
| 5 | H2-5 | WooCommerce security tips | https://virtina.com/woocommerce-security/ | longer tip checklist exists elsewhere, this post does not repeat it |
| 6 | H2-6 | post-migration security | https://virtina.com/secure-your-woocommerce-site-post-migration/ | loose access and backups during a move |
| 7 | H2-7 | WooCommerce bug-fix service | https://virtina.com/ai-powered-woocommerce-bug-fix/ | checkout repairs after cleanup |
| 8 | H2-8 | WordPress support and maintenance | https://virtina.com/wordpress-support-maintenance/ | primary service page |
| 9 | H2-8 | ecommerce website maintenance | https://virtina.com/website-maintenance/ | platform-agnostic maintenance |
| 10 | H2-8 | ecommerce store takeover | https://virtina.com/ecommerce-store-takeover/ | inheriting an unknown store |

- Do not link /ecommerce-low-cost-maintenance-services/ (its "$99 per month" conflicts with the maintenance page).
- Anchor rows 2 and 7 are different on purpose (bug guide versus service). Never repeat an anchor.
- Spacing: no two internal links within 120 words, rows 4 and 5 sit in different paragraphs with an H3 of text between them, and rows 8, 9, 10 sit in different sentences under separate H3s.
- **External (exactly 2, `target="_blank" rel="noopener noreferrer"`):** https://patchstack.com/whitepaper/state-of-wordpress-security-in-2026/ and https://wordpress.org/support/article/faq-my-site-was-hacked/ . All other sources (Sansec, Imperva, NIST, php.net, Hacker News, Anchor Host, WordPress and WooCommerce release pages) are named in plain text with the date. Patchstack is a security vendor, not an ecommerce platform competitor, so the competitor-domain rule is not triggered. Verify the WordPress.org hacked-site URL resolves without a redirect, or use the URL the redirect resolves to.
- Link text must never say "our guide", "check out our", "read our", "see our".

## 12. Image plan (4 images, every one shows its section's own content)

Rule source: user rule 2026-11-05 (screens and labels from the section itself, no metaphors). Memory also rejects generic person-at-desk images. CLAUDE.md asks for person-in-situation photos. The newer, more specific user rule wins here: screens and labels, no people, no logos, short big legible words. Quality floors stay: JPEG q90+, 4:4:4, no upscaling, view at 100%, 2x display size.

Style line to prepend to every prompt: "Photorealistic documentary photograph, sharp focus, natural window light, no people, no hands, no logos or brand marks, flat generic website UI, all on-screen text spelled exactly as quoted, large clean sans-serif capitals, fully legible."

### Featured (display 1309x500, ratio 2.618:1, file at least 1895x724)
Prompt: "[style line] Wide panoramic banner, ratio about 2.6 to 1, a desk with one wide monitor. The screen shows a WordPress store admin page with three equal panels side by side, titled UPDATES, 2FA and FIREWALL. Under each title, a small line reads GAP: NO PATCH YET, GAP: NOT THE LOGIN, GAP: BROWSER SCRIPTS. Centered above the monitor, plain text: WORDPRESS STORE SECURITY. Keep text at least 6 percent away from the left, right and top edges. Keep the bottom-right corner calm."
Alt (113 chars): `WordPress security dashboard screen with three panels, Updates, 2FA and Firewall, each marked with what it leaves open`

### Body image 1 (H2-2, 670x352 display, 1340x704 file)
Prompt: "[style line] A laptop on a desk showing a WordPress Updates screen. A table with columns PLUGIN, TYPE, STAGING TEST and a button UPDATE NOW. Rows: WOOCOMMERCE with TYPE SECURITY, FORMS PLUGIN with TYPE SECURITY, SLIDER PLUGIN with TYPE FEATURE. STAGING TEST shows PASSED, PASSED, PENDING. Landscape, ratio about 1.9 to 1."
Alt (118 chars): `WordPress updates screen listing WooCommerce and plugin updates with a staging test column before each update is applied`

### Body image 2 (H2-5, before the table)
Prompt: "[style line] A monitor on a desk showing a vertical stack of six horizontal bars, labelled top to bottom UPDATES, LOGIN 2FA, FIREWALL, SCANNING, BACKUPS, ROLES. At the right end of each bar, a small tag reads OWNER. A caption bar at the bottom reads NO SINGLE LAYER IS ENOUGH. Landscape, ratio about 1.9 to 1."
Alt (111 chars): `Monitor showing a stack of WordPress store security layers: updates, login, firewall, scanning, backups and roles`

### Body image 3 (H2-6)
Prompt: "[style line] A laptop on a desk showing a hosting backup screen. A list of four backups with the words DATABASE and FILES and dates. A button reads RESTORE TO STAGING. A green status line below reads RESTORE TEST PASSED. Landscape, ratio about 1.9 to 1."
Alt (121 chars): `Backup screen listing WordPress store backups with a restore to staging button and a RESTORE TEST PASSED status line`

Rules: 4 unique media IDs, body images identical size with `width=670 height=352 loading="lazy"`, featured not repeated in body, each `src` begins `https://virtina.com/wp-content/uploads/`, alt 80 to 150 chars (counted above, recount after edit), no vendor names or real version numbers in the images so they do not date. Resolution warning: a ChatGPT image may be narrower than 1895 px. Do not upscale. If under 1895 px, report to the user and ask which rule wins before using it. Offer 3 to 4 variants of the featured image. Check at 100%: could a reader tell which H2 this belongs to without the caption?

## 13. Must include

- The answer in the first two lines of the Summary.
- "Versions and figures are as of 6 November 2026" in the Introduction, and dates on every versioned fact.
- "Illustrative example, not a client case" in bold at the start of the scene.
- "Virtina's view" labels on every judgement: cadence, role advice, 2FA method ranking, firewall layering, store-specific incident additions.
- 10 to 15 semantic terms in prose: vulnerability disclosure, virtual patching, supply-chain compromise, credential stuffing, account takeover, broken access control, WAF, file integrity, least privilege, passkeys, TOTP, staging site, rollback plan, payment-page scripts, hosted payment fields, skimmer, SFTP, restore test.

## 14. Must NOT include

- A tip list. No 20-item sections. No H3 that is a tip from /woocommerce-security/. The only bullets are the five-item cadence and the numbered incident steps.
- Any Virtina hack-recovery story, client name, "we found", "in our experience", "we recovered", a fake case study, a fake byline or fake expert quote.
- Daily backups, free cleanup, SLA, price, response-time promise, detection time, named scanner or WAF product Virtina uses, PCI certification or QSA status.
- Any name of a security suite as "the best" and any competitor ecommerce domain link.
- Legal notification advice or a statement that any specific law applies.
- ChatSKU in any form.
- The cut stats list in section 9.
- Vendor-pitch framing. Em dashes (all four forms), semicolons, exclamation marks, banned words.

## 15. Uniqueness verification (MUST-FOLLOW sections 1 and 9)

- **Inventory freshness:** `last_updated` 2026-09-09 is stale. Posts after that are not indexed. The research REST sweep covers the gap through 43728 (2026-10-30). The publisher should refresh the inventory before the PUT.
- **CHECK 1, title overlap: PASS.** New title shares no run of 3 consecutive content words with 27691 ("WooCommerce Security: Tips to Keep Your Online Store Safe in 2022"), 38040 ("Magento Security Tips to Safeguard Your Online Store"), 36792, 37650 or the service pages. Shared words "security" and "WordPress" are not a 3-word run. Re-run mechanically against live titles.
- **CHECK 2, slug: PASS (moot).** The slug is the post's own existing slug and is unchanged.
- **CHECK 3, primary keyword: PASS.** "wordpress security" is the existing focus keyword of 17014 itself, kept.
- **CHECK 4, angle: PASS with a strict boundary.**
  - 27691 (/woocommerce-security/, HIGH risk): a 21-tip checklist for WooCommerce. This post is a map of what updates, 2FA and a firewall each leave open, with one 10-row layers table. It does not reproduce any of the 21 tip headings. If the creator is tempted to add a tip, link 27691 instead.
  - 36792 (MEDIUM): post-migration steps and a short incident section. This post handles incidents in one H2 and links to it for the migration context.
  - 38040 (LOW-MEDIUM): Magento-specific. Linked as the counterpart only.
  - 33663, 38710, 40127 (service pages): commercial. Wording used only through the allowed claims in H2-8.
  - No other Virtina post covers supply-chain incidents, checkout skimming through a plugin flaw, or passkey status in WordPress (research sweep).
- **CHECK 5, cluster saturation: PASS.** 4 sibling posts (27691, 36792, 38040, 37650) plus 3 service pages, under the 5-post line for posts. Sub-niche stated: layer gaps and trusted-update-channel attacks on WordPress stores.
- **Pages (pre-check 0):** research swept `/pages?search=security` and `/search?search=wordpress security`, matched by slug and H1. The `/posts?search=wordpress` call returned 429 and was not retried. The publisher should re-run it once after the cooldown.
- **8-gram check before the PUT (phrasing guard):** strip tags, `style` attributes and `<style>` blocks, lowercase, and compare 8-word shingles against: the 17014 backup (`content.raw`), 27691, 36792, 38040, 33663, and pages 38710 and 40127 (service wording must be paraphrased, never copied beyond 15-word quotes). Allowed overlaps only: TOC labels and template boilerplate. The author bio must not reuse a prior bio.
- **Competitor research (section 4c) gap:** the research says no competitor-analysis file exists for this job. MUST-FOLLOW 4c requires one before publish. The research notes include an incidental scan only. The orchestrator should run the 2-query, 3-page competitor pass or accept the incidental scan explicitly.

## 16. Publisher and orchestrator warnings

1. **Post 17014 is live.** MUST-FOLLOW section 8 says draft, but the post is published. A PUT that keeps `status: publish` changes the live page immediately. Fetch the live state first (memory: never blind-overwrite). Keep the live status and confirm with the user before pushing, or stage the HTML and push on their word.
2. **Thrive rendering.** The old post is Thrive-built. Thrive renders from `_tve_updated_post` private meta, which REST cannot write. After the push, compare `content.rendered` with the live page. An open-and-save in Thrive Architect may be needed. Never generate new Thrive elements.
3. **Wordfence.** Strip HTML comments from the body before the PUT (a 403 happens when REST paths appear in the body).
4. **Yoast.** Send `yoast_wpseo_title` and `yoast_wpseo_metadesc` in `meta` and verify with a `context=edit` GET. Existing values are the 2020 versions.
5. **Link check.** Run curl with redirects off on all 10 internal URLs and both external URLs. virtina.com may 429 curl, in which case retry later and do not read 429 as dead.
6. **Backup.** The JSON backup exists. Keep it. Also keep the old featured image 17020 in the library, not reused.
7. **Inventory.** Update the 17014 entry (title, date, excerpt, Format E) after the push.
8. **Unverified items the creator must handle with care:** role-based least privilege, Two Factor add-on provenance, the Essential Plugin details (single source), the Smart Slider details (relay), PCI scope for hosted payment fields. Wording is fixed above.

**Locked:** thesis, title, H1, slug, meta title and description, Format E, the 8 body H2 texts and order, the layers table columns and rows, the stat list and the cut list, the illustrative-scene label, the Virtina-claims fence in H2-8, the link table and anchors, the two external links, the image plan (4 images), and the banned items list.
**Creator judgment:** exact paragraph wording, the scene's specifics (within the no-numbers, no-names fence), the PAA answers' phrasing, whether to include the optional Verizon 31%, and the order of H3s inside a section.
