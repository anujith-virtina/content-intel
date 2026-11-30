---
title: Research notes, WordPress for eCommerce security refresh (post 17014)
client: virtina
date: 2026-11-06
topic: Refresh of "WordPress for eCommerce: Security Enhancements in 2020" for 2026
audience: B2B and B2C ecommerce leaders running WordPress/WooCommerce
stage: research
slug: wordpress-ecommerce-security-refresh
---

# Research notes: WordPress eCommerce security refresh (WP post 17014)

Researched 2026-11-06. Live URL: https://virtina.com/wordpress-for-ecommerce-security-enhancements-in-2020/ (published 2020-04-03, last modified 2023-05-12). Backup exists: `clients/virtina/output/research/wp-security-2020-backup-2026-11-06.json` (content.raw, Thrive `tve_updated_post`, tve_custom_css, Yoast fields, categories [128,234,82,287,183,79,124], featured_media 17020). Old Yoast focus keyword: "wordpress security".

Tool limits this run: no Bash/curl. HTTP status codes could not be read directly. WebFetch follows same-host redirects silently, so "returned content" is not proof of "200 with no redirect". The brief's no-redirect rule is NOT satisfied for the URL check in section 7. Re-check with curl before linking.

Quote rule used: quotes are under 15 words; everything else paraphrased.

---

## 0. Pre-flight: inventory and uniqueness

- `published-posts-inventory.md` has `last_updated: 2026-09-09` (58 days stale; rule says refresh at 7). The REST sweep below shows posts through at least 43728 (2026-10-30) not in the inventory. Inventory refresh still owed.
- This is a REFRESH of an existing URL (17014), not a new post. Slug stays. Checks 2 and 3 are moot for the slug. Checks 1, 4, 5 matter for H1/angle versus siblings.
- Cluster count (security/hardening of WordPress, WooCommerce, Magento stores): 17014 (self), 27691, 36792, 38040, 37650 (inventory mention), plus service pages 33663, 40127, 38710. That is 4 sibling posts + 3 service pages. Below the 5-post saturation line for posts, but at the edge once service pages are counted. Sub-niche must be stated (see section 9).
- Pages swept: `/wp-json/wp/v2/search?search=wordpress security`, `/pages?search=security`. `/posts?search=security` worked. `/posts?search=wordpress` returned HTTP 429 (not retried, per the 429 rule). `/search` results matched on slug/URL, not stored title.

### Existing Virtina content on security / WordPress, with H2s (overlap risk)

| ID | URL | Type, date | Real H1 / H2s fetched 2026-11-06 | Overlap risk |
|---|---|---|---|---|
| 17014 | /wordpress-for-ecommerce-security-enhancements-in-2020/ | post, 2020 | The page being refreshed | n/a |
| 27691 | /woocommerce-security/ | post, 2022-05-16, ~3,800 words | H1 "WooCommerce Security: Tips to Keep Your Online Store Safe in 2022". H2s: Is WooCommerce Secure in 2022?; WooCommerce Website Security Issues in 2022; Top Security Tips to Keep Your WooCommerce Store Secure (21 H3 tips: robust plugins, secure login, limit brute force, strong passwords, SSL, 2FA, spam, wp-config, restrict content, backup, rename login page, firewall, activity log, malware scan, usernames, FTP, geoblocking, user management, restrict file editing, updates, security plugins); Security is a Priority...; Final Note; FAQs | HIGH. Same checklist territory (2FA, firewall, backups, scanning, updates). Cites three unsourced stats (29% malicious traffic, 5M sites, "99%" from renaming login). The refresh must NOT be another 20-tip list. |
| 36792 | /secure-your-woocommerce-site-post-migration/ | post, 2024-09-13, ~1,100 words | H2s: Assessing Security Risks Before Migration; Secure Data Migration; Implementing Robust Security Measures Post-Migration; Monitoring And Maintenance; Handling Security Incidents; Essential Tools For WooCommerce Security. H3s: Sucuri, BackupBuddy, Jetpack, Firewall and CDN, Malware Detection | MEDIUM. Owns "after a migration" and has a short "Handling Security Incidents" H2. Link to it for incident detail rather than duplicating; name tools generically (brand.md: competitors rule does not cover Sucuri, but avoid vendor-pitch feel). |
| 38040 | /magento-security-tips/ | post, 2025-01-15, ~3,000 words | H2s: Summary; Magento Security Best Practices; Steps to Enable 2FA in Magento. 15 H3 tips incl. WAF, backups, security scan, audits | LOW-MEDIUM. Magento-specific; same tip categories. Different platform. Cite as the Magento counterpart only. |
| 33663 | /ecommerce-low-cost-maintenance-services/ | PAGE, service | H1 "Why Subscribe Ecommerce Maintenance Services". H3s include Security Vulnerabilities, Ongoing Maintenance, Backup and Recovery Management. Wording: "Constant vigilance against hacks, breaches, and data vulnerabilities..." ; "$99 per month subscription" | MEDIUM (commercial). Do not duplicate its pitch. Its price claim differs in form from the 38710 page. |
| 40347 | /woocommerce-bug-fix-guide/ | post, 2025-11-04 | No substantive security coverage. Mentions a security plugin can block gateway traffic. | LOW. Link target for "security plugin blocks checkout" nuance. |
| 38710 | /wordpress-support-maintenance/ | PAGE, service | see section 6 | CTA target |
| 40127 | /website-maintenance/ | PAGE, service | see section 6 | CTA target |
| 36887/38586 | reasons-to-choose-specialized-woocommerce-agency; woocommerce-developer-for-ecommerce-success | posts | Mention security only in passing (inventory excerpt) | LOW |

Also in the search sweep, same topic neighbours but not security: 35018 best-ecommerce-hosting (hosting security mentioned); 10636 wordpress-speed-optimization-plugins; 37745 best-wordpress-ai-plugins; 43110 / 42582 Magento support cliff posts (end-of-support theme: the refresh can reference "unsupported = unpatched" by analogy only).

Old internal links inside 17014 to re-check before reuse: `/wordpress-development` (see section 7), `/risks-in-social-media-integration-to-your-business` (anchor text "vulnerabilities on your website" points at a social-media post; mismatched), `/what-to-expect-from-the-new-wordpress-5-4` (anchor "update WordPress" points at a 2020 release post; stale). Not fetched this run.

---

## 1. Current threat picture (2025 to 2026)

### 1a. Vulnerability volume and plugin share (Patchstack, primary, fetched)

Source: Patchstack, "State of WordPress Security in 2026", https://patchstack.com/whitepaper/state-of-wordpress-security-in-2026/ . Page shows "Date updated: 25.02.2026". Data year: 2025.

| Stat | Exact wording / figure | Status |
|---|---|---|
| Total new vulnerabilities, 2025 | "Overall 11,334 new vulnerabilities were found in the WordPress ecosystem in 2025." | Verified at source |
| Year-over-year | 42% increase vs 2024 | Verified at source (the 2024 base of 7,966 appears only in secondary coverage: unverified) |
| Where they sit | 91% plugins, 9% themes, 6 in core (low priority) | Verified at source |
| Unpatched at disclosure | "46% of vulnerabilities did not receive a patch by the time of disclosure." | Verified at source |
| Speed of exploitation | Weighted median time to first exploit is 5 hours (heavily exploited vulns) | Verified at source |
| High impact vulns | "approximately half of high impact vulnerabilities get exploited within 24 hours" | Verified at source |
| Host-level protection | Traditional defenses blocked 12% of WordPress-specific exploit attacks in study one; 26% of total attacks in study two | Verified at source (study design not read in full: describe as "Patchstack's tests", not as a universal rate) |
| Premium components | 76% of their vulnerabilities exploitable; three times more Known Exploited Vulnerabilities than free ones | Verified at source |
| Most exploited class | Broken Access Control | Verified at source |

Conflicts: secondary outlets give plugin share as 92%, or 96 to 97%. These differ by how themes are counted. Use Patchstack's own 91%/9%.

### 1b. Wordfence (primary site, but pages edge-blocked: figures NOT verified at source)

Wordfence blog pages returned empty to WebFetch (Q4 2025 report, Q2 2026 report, 2024 supply-chain posts). Everything below came from WebSearch result text only. Treat as `[unverified at source]`. Do not publish unless re-checked in a browser.

- Q4 2025 report (https://www.wordfence.com/blog/2026/02/quarterly-wordpress-threat-intelligence-report-q4-2025/): 2,213 vulnerabilities published, up 19.2% on the prior quarter; 131 high-threat. [unverified at source]
- Q2 2026 report (https://www.wordfence.com/blog/2026/09/quarterly-wordpress-threat-intelligence-report-q2-2026/, published 2026-09-29 per search text): 2,073 vulnerabilities (down 24.3% quarter on quarter); 10.4 billion WAF attacks blocked; 18.2 billion brute-force attacks blocked; 573K infected sites; top class XSS (600), then missing authorization (416), SQL injection (213). [unverified at source]
- Wordfence 2024 Annual report (PDF, 2025-04-08): vulnerabilities up 68% on 2023. [unverified at source; PDF not fetched]
- Fetched from Wordfence's feed (primary, readable): weekly report 2026-10-26 to 2026-11-01, published 2026-11-05: 549 vulnerabilities disclosed, 508 patched, 41 unpatched; severity split 6 low, 394 medium, 132 high, 17 critical. The text said "351 WordPress plugins, 4 themes", which does not add to 549 in the extract; the feed text was truncated. Use "hundreds of plugin vulnerabilities in a single week" only, or re-read the page.
- A "2025 annual Wordfence report" was not found. Do not claim one exists.

### 1c. Bots, credential stuffing, and the 2020 post's "brute force" framing

- Imperva 2025 Bad Bot Report (published 2025-04-15, 2024 data), https://www.imperva.com/blog/2025-imperva-bad-bot-report-how-ai-is-supercharging-the-bot-threat/ : automated traffic was 51% of all web traffic in 2024, the first time in a decade it passed human activity; bad bots were 37% of all internet traffic, up from 32%; account takeover attacks rose 40% in 2024. Verified at source. The page gives NO retail percentage. Travel overtook retail as the most targeted sector at 27% of bad-bot attacks. Imperva is a security vendor: cite as vendor data. Not WordPress-specific.
- Verizon DBIR 2026 (https://www.verizon.com/business/resources/reports/dbir/): page says 31% of breaches begin with exploiting a software vulnerability, now ahead of stolen passwords as the top entry route; also says 48% of breaches involve ransomware. Verified on the page. The 2025 edition figures (credential abuse 22%, vulnerability exploitation 20%) came from vendor summaries only: `[unverified at source]`, cut them.
- No primary, WooCommerce-specific credential-stuffing statistic was found. Do not invent one. Honest line: credential stuffing is real and generic bot data shows it rising, but no WooCommerce-specific rate was located. The 6.4 billion brute force per month figure circulating on blogs traces to a third-party blog; unverified, cut it.
- OWASP Top 10:2025 (https://top10.owasp.org/2025 , fetched): A01 Broken Access Control, A02 Security Misconfiguration, A03 Software Supply Chain Failures, A04 Cryptographic Failures, A05 Injection, A06 Insecure Design, A07 Authentication Failures, A08 Software or Data Integrity Failures, A09 Security Logging and Alerting Failures, A10 Mishandling of Exceptional Conditions. Page gave no release date (copyright 2021-2025). Useful for naming categories; it lines up with Patchstack's top class and supply chain.

### 1d. Supply-chain attacks on plugins (documented incidents)

| Date | Incident | What is known | Source quality |
|---|---|---|---|
| 2024-06-22 to 24 | WordPress.org plugin supply-chain attack (Social Warfare first; Wordfence found 4 more in the first post, later more) | Developer accounts with commit access were taken over after credential reuse from an outside breach. Payload created rogue admins, SEO spam, cryptominer. Wordfence listed CVE-2024-6297 (CVSS 10.0). | Wordfence pages edge-blocked: `[unverified at source]`, from search text. Strong lesson for 2FA on accounts. |
| 2025-07-09 to 11 | Gravity Forms download compromised (versions 2.9.11.1 and 2.9.12 reported) | Patchstack (fetched, published 2025-07-11, updated to 07-12): code in the plugin called gravityapi.org (registered 2025-07-08), could create admin users and run code. Only manual downloads and Composer installs were affected, not automatic updates. Fixed in 2.9.13. Patchstack says the infection did not look widespread. | Patchstack page fetched: https://patchstack.com/articles/critical-malware-found-in-gravityforms-official-plugin-site/ . Affected-version detail is a reporter's claim that Patchstack itself said it had not confirmed. Vendor statement relayed second-hand only. |
| 2025-08-08 (planted) to 2026-04-05/06 (activated), closed 2026-04-07, force-updated 2026-04-08 | Essential Plugin portfolio (31 plugins closed) | A buyer ("Kris") acquired the business from a Flippa listing in early 2025; version 2.6.7 added the backdoor on 2025-08-08; activated 2026-04-05/06; WordPress.org closed all 31 plugins on 2026-04-07 and force-updated 2026-04-08 to 2.6.9.1. The cleanup update did NOT clean wp-config.php. Discovered when a WordPress.org warning appeared in wp-admin. | Single primary-style source: Austin Ginder's write-up, https://anchor.host/someone-bought-30-wordpress-plugins-and-planted-a-backdoor-in-all-of (a hosting operator who did the forensics). Also covered by TechCrunch (2026-04-14, URL seen in search, not fetched). Install totals vary across outlets (70,000+ sites vs 400,000 installs): `[unverified]`, cut counts. The author says WordPress.org has no mechanism to review plugin ownership transfers (his claim). |
| 2026-04-07 (about 6 hours) | Smart Slider 3 Pro build 3.5.1.35 | Nextend's update system was accessed by an unauthorized party; malicious Pro build pushed for about six hours, pulled, update servers shut down; fixed in 3.5.1.36. Free edition not affected. Anyone who updated in that window should treat the site as compromised. | Fetched The Hacker News (2026-04-10), which cites Patchstack's analysis and Nextend's statements. Secondary relay. CVE-2026-34424 appears in search results only: `[unverified]`. |
| 2026-06 | ShapedPlugin Pro plugins | Wordfence PSA title says backdoored Pro plugins were distributed via official channels. Page edge-blocked. | Title only: `[unverified at source]`. Name only if re-verified. |
| 2026-07 | Wordfence PRISM detected a backdoored plugin "within two hours" | Title only from search. | `[unverified]` |
| 2026-10-19 | Patchstack listing: "UpdraftCentral key compromise and backdoors" | Title and date only from the Patchstack article index (fetched). Relevant: a backup-tool vendor incident. Details not read. | Title only |

Pattern for the post: attackers target the trusted channel (a purchased plugin, a vendor's update server, a developer account), not just old unpatched code. Consequence for advice: "turn on auto-updates for everything" has a real counter-case (Smart Slider: a signed update was the attack). Honest guidance: auto-update for security-critical and low-risk plugins, stage and delay big ones, keep tested backups, watch for ownership changes.

### 1e. Checkout skimming / Magecart for WooCommerce

- FunnelKit "Funnel Builder" (WooCommerce checkout/upsell plugin). Sansec Forensics Team, published 2026-05-14, https://sansec.io/research/funnelkit-woocommerce-vulnerability-exploited (fetched): all versions before 3.15.0.3 affected; more than 40,000 WooCommerce stores; CVE-2026-47100, CVSS 4.0 score 8.7; unauthenticated attackers can inject arbitrary JavaScript into every checkout page via the plugin's "External Scripts" setting; observed payload disguised as a Google Tag Manager loader that opens a WebSocket and streams a skimmer taking card numbers, CVVs, billing details. FunnelKit shipped a fix within 36 hours and pushed it to older branches with WordPress.org. Remediation: update and review Settings > Checkout > External Scripts. Verified at source (vendor-side forensic firm). Sansec sells monitoring: note commercial interest.
- Also: The Hacker News coverage said the page's sample of 1,300 sites showed 3 with signs of compromise in nine days (as relayed in search text; not fetched): `[unverified]`, cut.
- Sansec tags the entry "magecart". Older WooCommerce skimmers (2020 to 2023, Sucuri reports) are not needed.
- PCI SSC (blog, fetched, https://blog.pcisecuritystandards.org/just-published-pci-dss-v4-0-1): PCI DSS v4.0.1 published 11 June 2024; limited revision, no new requirements; added applicability notes on managing payment page scripts under Requirement 6; v4.0 retired 31 December 2024; the March 31, 2025 effective date for the previously future-dated requirements is unchanged. Requirement numbers 6.4.3 (payment page script inventory/authorization/integrity) and 11.6.1 (change and tamper detection on payment pages) were confirmed only by vendor and consultant pages, not by PCI SSC text I could read. Say "the payment-page script requirements that became mandatory 31 March 2025" and add the numbers only after checking the standard. Whether a merchant using a hosted payment field is in scope for these is an assessor question: do not state it.
- Virtina's own gateway page says "card never touches your server" and "usually keeps a store in the simplest PCI self-assessment scope" (both fragments from /woocommerce-payment-gateway-integration/). Use to link, with the caveat that this does not remove script-injection risk on the page that hosts the payment frame.

---

## 2. Current versions and update behaviour (as of 2026-11-06)

| Item | Fact | Source |
|---|---|---|
| Latest WordPress | 7.1.4, security release, 2026-10-28. Same day 7.0.8 for the 7.0 branch. Page says only the most recent in the 7.1 series is safe to use. | https://wordpress.org/download/releases/ ; https://wordpress.org/news/category/releases/ |
| Latest pre-release | 7.2 Beta 4, 2026-11-03 (next beta scheduled 2026-11-10 per Dev Chat agenda) | releases category; make.wordpress.org/core |
| WordPress 7.1 | "Mary Lou", released 2026-08-19 | releases category |
| WordPress 7.0 | "Armstrong", released 2026-05-20 (announcement dated 2026-05-20). Headlines: AI Client in core, revamped dashboard. Announcement says nothing about passkeys, 2FA, or security. | https://wordpress.org/news/2026/05/armstrong/ |
| 7.1.4 content | 13 items: 12 vulnerability fixes plus a root-certificate update; includes an upgrade-process flaw that can lead to remote code execution during the upgrade window, several stored XSS, a stored DoS in the Interactivity API. Fixes backported "currently through 4.7". Auto-update starts on its own; post still says to update immediately. | https://wordpress.org/news/2026/10/wordpress-7-1-4/ |
| Security releases cadence | 7.1.1 (09-17), 7.1.2 (09-22), 7.1.3 (10-06), 7.1.4 (10-28): four security releases in about six weeks | releases category |
| Latest WooCommerce | 11.2.2, 2026-11-04, a security release "with multiple security updates", needs a database update. Hardening of Store API cart quantities, REST API key authentication, local pickup tax at checkout; two wc-admin Jetpack endpoints now require an administrator browser session. | https://developer.woocommerce.com/2026/11/04/woocommerce-11-2-2/ ; https://wordpress.org/plugins/woocommerce/ |
| WooCommerce prior | 11.2.1 (2026-10-09), 11.2.0 (10-07), 11.1.0 (09-03), 11.0.0 (08-04) | https://developer.woocommerce.com/category/releases/ |
| WooCommerce requirements | Requires WordPress 7.0+, PHP 7.4+ (8.0+ recommended); 7+ million active installs; tested up to WP 7.1.4 | wordpress.org/plugins/woocommerce |
| Conflict | Inventory text says WooCommerce 11.0 released Aug 4, 2026. Matches the release list. No conflict. | |

Auto-update behaviour (developer.wordpress.org/advanced-administration/upgrade/upgrading/ , fetched; the old wordpress.org/documentation URL 301-redirects there):
- Automatic background updates are on by default for most sites. Four types: core, plugin, theme, translation.
- Core: existing installs get minor (maintenance and security) core updates by default. Since WordPress 5.6, new installs also get major updates unless a version-control checkout is detected.
- Plugins and themes: by default they update automatically only when the WordPress.org API flags them, typically a critical security patch. Enabling all of them is a filter (`auto_update_plugin`, `auto_update_theme`).
- `WP_AUTO_UPDATE_CORE` accepts true, false, or 'minor' and overrides the Updates screen. `AUTOMATIC_UPDATER_DISABLED` true turns everything off; the docs call that strongly discouraged.
- The per-plugin "Enable auto-updates" toggle in the Plugins screen (added in WordPress 5.5, 2020) is NOT in the page I fetched. I know it from background knowledge: `[unverified in fetched sources]`. Verify on developer.wordpress.org before stating a version number.
- Practical hosting caveat (not from a source): managed hosts may disable or override auto-updates. Say "check with your host", not as fact about any host.
- The 2020 post said "may even turn on Auto Update". It conflated core with plugins and made no distinction. The refresh needs the split above.

WordPress 6.8 password hashing (make.wordpress.org/core/2025/02/17/wordpress-6-8-will-use-bcrypt-for-password-hashing/ , fetched, posted 2025-02-17, modified 2025-04-01):
- User passwords moved from phpass portable hashing to bcrypt in 6.8.
- Passwords are pre-hashed with SHA-384 to avoid bcrypt's 72-byte limit; new hashes carry the `$wp$2y$` prefix.
- Old phpass (`$P$`) hashes keep working and are upgraded when the user next logs in or changes the password.
- Application passwords, password reset keys, personal-data-request keys and the recovery-mode key moved to BLAKE2b via Sodium (`$generic$` prefix). Post passwords stay on phpass.
- A filter (`wp_hash_password_algorithm`) lets servers that support it opt into Argon2id.
- Site owners need no action. Plugins that touch hashes directly may need updating. No downgrade: after a user's hash is upgraded, they may be locked out on 6.7 or earlier until reset. A comment says MD5 login support was later reinstated (low confidence, comment only).
- Honest framing: this makes stolen password hashes harder to crack offline. It does nothing against phishing, credential stuffing with a correct password, or a vulnerable plugin.

PHP: the 2020 post says PHP 7 is the target and "7.0 or below will have no security support". Now outdated. Current floor stated by WooCommerce listing: PHP 7.4 minimum, 8.0+ recommended. The two-factor add-on below requires PHP 8.2. I did not fetch php.net supported-versions; the refresh must check it before naming a PHP version as "supported".

---

## 3. Current best practice

### 3a. Two-factor authentication and passkeys: honest status

- WordPress core (7.0, 7.1) does not ship two-factor or passkeys. Nothing in the 7.0 announcement, the 7.1.4 post or the make.wordpress.org agenda I read mentions it (agenda partly unread: 36,816 characters were not read). State it as "as far as the release announcements and plugin pages show, core has no built-in 2FA or passkey login as of 2026-11-06."
- The "Two Factor" plugin (https://wordpress.org/plugins/two-factor/ , fetched): version 0.17.0 (changelog 2026-09-25), 100,000+ active installs, tested to WordPress 7.1.4. Providers: authenticator-app TOTP (recommended), email codes, backup codes. FIDO U2F was "deprecated and removed due to loss of browser support". WebAuthn/passkeys are NOT built in: the FAQ points to a separate add-on. I did not confirm that it is a WordPress core-team project from the page; do not call it an official core feature.
- "Two-Factor Provider: WebAuthn" add-on (https://wordpress.org/plugins/two-factor-provider-webauthn/ , fetched): single maintainer (Volodymyr Kolesnykov), version 2.6.2, last modified 2026-10-15, 2,000+ active installs, adds WebAuthn/passkeys (Windows Hello, Touch ID, YubiKeys); requires WordPress 6.0+ and PHP 8.2+ (changelog showed 8.1 earlier). Small install base and one maintainer: say so.
- Security suites (Wordfence, others) offer their own 2FA. Not verified this run. Name none.
- NIST SP 800-63B-4 (https://pages.nist.gov/800-63-4/sp800-63b.html , fetched; page timestamp 26 Aug 2025; supersedes 800-63B): verifiers shall offer at least one phishing-resistant option at AAL2; passwords are not phishing-resistant; "syncable authenticators" (the passkey class) are permitted at AAL2 but not AAL3 because the private key is exportable; no composition rules (no forced symbols); no periodic forced rotation; minimum 15 characters for single-factor passwords, 8 when only part of MFA; check against a blocklist. The page does not use the word "passkey". Only about the first 100,000 of 288,876 characters were read. The 2020 post's "security question on login" idea and forced complexity advice run against this guidance. Note NIST targets government identity systems; present as the reference standard, not a legal duty for a retailer.
- FIDO Alliance (https://fidoalliance.org/passkeys/ , fetched): passkey is a FIDO sign-in credential unlocked with biometrics or PIN; page says passkeys are phishing resistant by design. Adoption: survey commissioned by FIDO in 2024, 53% of people had enabled passkeys on at least one account. 2025: FIDO's own consumer report says 36% had an account compromised due to passwords and 48% abandoned a purchase because they forgot a password. Vendor-sourced stats ("99.99%", "81%", "20%") have no dates or methodology: cut. The 48% abandoned-purchase stat is consumer-side and FIDO-sponsored: label it so if used.
- CISA phishing-resistant MFA page: URL tried returned 404. No CISA figure used.

### 3b. Other layers (sources found)
- WAF: Patchstack tests above show host-level defenses blocked 12% and 26% in two studies. Do not extend to "WAFs don't work." Say "no single layer is enough; test results vary by attack type." Wordfence's blocked-attack volumes are unverified.
- Malware scanning: WordPress.org hacked-site FAQ advises both application-level and remote scanners because no single tool catches everything (paraphrase).
- Backups: developer.wordpress.org backup page (fetched): two parts, database and files; weekly for small sites, daily for busy ones; always before upgrades or moves; keep copies in different locations; keep three to five recent versions. The page does NOT recommend test-restoring, only checking automated backups manually "once in a while". The Essential Plugin forensics (Anchor Host) used daily offsite restic backups to pin the infection to a 7-hour window on 2026-04-06: a real-world example of backup value. Test-restore advice comes from Virtina's own maintenance page ("verify backups with restore tests"), not from WordPress.org.
- Least privilege: developer.wordpress.org hardening page (fetched) covers database-user privileges (SELECT, INSERT, UPDATE, DELETE normally enough, but this can break schema updates), file permissions (examples 755 dirs, 644 files), `DISALLOW_FILE_EDIT` (stops dashboard file editing, not uploads), HTTPS for admin, avoid the "admin" username, strong unique passwords, two-step login. It does NOT cover WordPress user roles. Role advice (Administrator vs Shop manager vs Editor) is from general knowledge: `[unverified in fetched sources]`; check WooCommerce docs before naming roles.
- WooCommerce docs security FAQ (https://woocommerce.com/document/woocommerce-security/ , fetched): stresses keeping WordPress and all plugins up to date; PCI duty depends on payment setup (integrated gateway requires it, offsite gateways lighter); warns one badly designed plugin can put the whole site at risk; recommends buying extensions from WooCommerce.com but admits a commercial interest. It does not mention 2FA or backups. Avoid repeating the WooCommerce.com-only plugin advice (conflicts with the supply-chain facts above).
- Verizon 2026 and Patchstack both say exploitation of vulnerabilities is the dominant entry route; Patchstack's 5-hour figure drives the update-cadence argument.

---

## 4. Security layers table (what each protects and does NOT protect)

Built from the sources above plus plain logic. Cells marked (L) are logic/not a cited stat.

| Layer | Protects against | Does NOT protect against |
|---|---|---|
| Timely core, plugin, theme updates (and PHP) | Known, patched flaws (Patchstack: median 5 hours to first exploit on heavy-hit bugs) | Flaws with no patch at disclosure (46%); a malicious update from a compromised vendor (Smart Slider, Gravity Forms, Essential Plugin) |
| Auto-updates | Delay between patch and install | Bad or malicious releases; compatibility breakage on a live checkout (L) |
| Strong unique password + password manager | Guessing, reuse after another site's breach (L) | Phishing, malware on the admin's laptop, a vulnerable plugin |
| 2FA (app-based) / passkeys | Stolen or guessed passwords; account takeover of admins and plugin-repository developers (the 2024 attack began with reused developer passwords: Wordfence, unverified at source) | Plugin vulnerabilities that bypass login (Broken Access Control); site-level malware already planted. SMS/email codes are weaker than app/passkey (L). |
| bcrypt hashing (WordPress 6.8+) | Offline cracking of stolen user-table hashes | Anything that does not involve stolen hashes |
| Web application firewall (host, plugin, or edge) | Many generic and known-pattern attacks; virtual patches for known plugin bugs | Novel or logic-flaw exploits; Patchstack's tests show real gaps (12% and 26% blocked in two studies); attackers with valid admin credentials |
| Malware / integrity scanning | Detects files changed or planted after the fact | Preventing the first compromise; sophisticated skimmers that load from remote scripts and hide when an admin is logged in (L, supported by Sansec's description of remote-loaded payload) |
| Backups with tested restores | Recovery time after ransomware, bad update, or compromise; pinpointing when infection began | Stopping the attacker returning through the same hole; data stolen before the restore |
| Least-privilege roles and file permissions | Damage from one compromised staff account; dashboard file edits (DISALLOW_FILE_EDIT) | Attackers who gain an admin account or upload files through a plugin bug |
| HTTPS/TLS | Interception in transit; browser trust warnings | Server compromise, plugin bugs, JavaScript injected into your own checkout page |
| Payment-page script control and monitoring | Skimmers like the FunnelKit case, inventory of third-party scripts (PCI payment-page script requirements, in force 31 March 2025) | A skimmer that is already an authorised script; weak admin access |
| Hosted payment fields / offsite gateway | Keeps raw card data off your server; usually lighter PCI scope (WooCommerce docs; Virtina gateway page) | Script injection on the page around the payment frame; account takeover |
| Hosting hygiene (isolated accounts, current PHP) | Cross-site contamination on shared servers (L) | Application-level bugs in your own plugins |
| Vetting and removing plugins | Smaller attack surface (91% of vulns are in plugins) | Trusted plugins that change hands (Essential Plugin) |
| Incident plan (who, what, when) | Hours lost in the first panic | Nothing preventive |

---

## 5. FAQ material

Candidate questions (all must be answered in 2 to 3 short sentences; direct answer first).

1. How often should I update WordPress plugins?
   - Evidence: Patchstack median 5 hours to first exploit on heavily attacked bugs, and about half of high-impact bugs exploited in 24 hours. WordPress 7.1 had four security releases in about six weeks (Sept 17 to Oct 28). WooCommerce 11.2.2 was a security release (Nov 4). Virtina's maintenance page says "At least once a month" for updates in general and "implemented immediately" for security updates (wording below).
   - Honest synthesis: apply security releases as soon as possible after a quick check on staging for checkout; batch non-security updates at least monthly. This is a recommendation, not a cited rule.
2. What should I do if my WordPress store is hacked? (WordPress.org "FAQ: My site was hacked", https://wordpress.org/support/article/faq-my-site-was-hacked/ , fetched; 15 steps, paraphrased)
   1. Stay calm. 2. Document what you see and when (with time zone) and recent changes. 3. Scan with both application-level and remote scanners. 4. Scan your own computers. 5. Check with the host (shared-server impact, IP blacklisting). 6. Watch for blacklisting; register with Search Console. 7. Strengthen access (long unique passwords for SFTP, WP-Admin, host panel, database; consider 2FA). 8. Force password resets and replace the secret keys in wp-config.php to sign everyone out. 9. Back up the infected state as a reference. 10. Remove the infection: copy fresh wp-admin and wp-includes by SFTP, then review wp-content, .htaccess and common theme files. 11. Use WordPress.org Hacked/Malware forums if needed. 12. Update WordPress once clean. 13. Change passwords again. 14. Work out how it happened. 15. Harden.
   - Store-specific additions NOT in the WordPress.org page (mark as Virtina-authored judgement, or cite): check the checkout for unknown scripts (FunnelKit remediation: review External Scripts), contact your payment processor (the Sansec case involved stolen card data), and review admin users. Do not give legal breach-notification advice; say "ask counsel", since laws vary by state.
   - Google's hacked-site doc could not be fetched (404): no Google source used.
3. Buyer Q: Do I need a firewall plugin if my host has one? Answer from Patchstack tests: layers overlap but do not equal each other; host WAFs did somewhat better against generic bugs than vendor suites in Patchstack's second study (page says "somewhat better"), so the answer is "yes, ask what the host's WAF blocks and who updates its rules". Keep it hedged.
4. Buyer Q: Are free plugins less safe than paid ones? Patchstack: premium components had three times more Known Exploited Vulnerabilities and 76% exploitable. Price is not a safety signal. Source: verified Patchstack page.
5. Buyer Q: Is WordPress itself secure for ecommerce? Patchstack: 6 core vulnerabilities reported in 2025, all low priority, against 11,334 in total. The risk is the plugin layer and operations, not core. (Core still ships frequent security releases: 7.1.4 fixed 12.)
6. Buyer Q: What does a security-maintenance plan actually cost / include? Only answer with Virtina's published terms (section 6), with the daily-vs-weekly backup contradiction resolved first.
7. Buyer Q: Should I switch on passkeys? Honest answer in section 3a.
8. Buyer Q: Do automatic updates break my checkout? Say possible; stage and keep a rollback plan (Virtina's page: "Test updates in staging, release with a checklist, keep a rollback plan.").

---

## 6. What Virtina can claim (service pages fetched 2026-11-06; nothing invented)

### 6a. /wordpress-support-maintenance/ (page 38710). H1 "WordPress Maintenance by Certified Experts"
H2/H3: We've Got Your WordPress Covered; What is included in WordPress Support (Data Backup; Core, Plugin & Theme Update; Security Checks & Updates; Down Time Monitoring); WordPress Maintenance Packages; They Are Happy; Why Choose Virtina...; FAQ About WordPress Support & Maintenance; Trust Virtina - Certified WooExperts...; Let's talk.

Relevant wording (verbatim fragments, each under 15 words):
- Backups: "Regular physical or cloud backups of your store's data to insure you against data loss"
- FAQ backups: standard is daily backups stored on off-site servers (wording: "Our standard is daily backups" plus off-site servers). Package table: Cloud Backup "Once a week"; local backup not included.
- Updates: "Regular timely updates of plugins, core and themes to ensure your website is always updated"
- FAQ: "Security updates are treated with the highest priority and implemented immediately"
- Security: "Continuous monitoring and protection against virus attacks, hackers and malware."
- Package table: Security Scans Yes; Security Updates Yes; Malware Scan and Removal Yes; Uptime Monitoring Yes; Response Time 24 hours.
- Monitoring: "We continuously monitor your website and server and get alerted if there is any downtime."
- Breach FAQ: experts "are equipped to quickly identify the issue".
- Price: Essential plan shown as "$249/month $99/month" (struck-through $249, now $99); extra hours "Regular $115/hour, Maintenance Special Rate-$99/hour"; "You can upgrade, downgrade, or cancel at any time without long-term commitments."
- Exclusion: "Maintenance does not include fixes for existing bugs, custom development, or emergency troubleshooting." Priority Fixes shown as "Additional".
- No SLA mentioned.

Inconsistencies to resolve BEFORE quoting: (1) FAQ says daily backups but the Essential plan table says cloud backup once a week; (2) the table lists Malware Scan and Removal "Yes" yet the exclusion line says emergency troubleshooting is not included and priority fixes are extra: a hacked-store cleanup may be billable; (3) the FAQ contact section has unfilled placeholders such as "[Your Support Email Address]". Recommend the post says "see current package details" and does not state daily backups, uptime guarantees, or that cleanup is included. Ask the client to fix the page or confirm.

### 6b. /website-maintenance/ (page 40127). H1 "eCommerce Web Services: Maintain, Secure and Speed Up Your Store"
H2s: What Happens Without Maintenance?; Platforms We Maintain; Why Choose These Services for Your Store?; Is Your Speed Costing Conversions?; How Our Process Works; Proof and trust; Ready to Upgrade Your Store?; FAQs; Let's talk.

Relevant wording:
- Security Hygiene card: "Apply patches on schedule, review access, verify backups with restore tests."
- Reliability card: "Test updates in staging, release with a checklist, keep a rollback plan."
- Without maintenance: "Security risks grow as patches age"
- WooCommerce: "We keep WordPress and WooCommerce updated, trim plugin bloat"; "Database, PHP, and security tasks run on a predictable schedule."
- Maintenance card: "Updates, security checks, backups, uptime monitoring"
- Care step: "Monthly report, updates, and continuous improvements."
- FAQ updates: "At least once a month." Security tips: "Use strong passwords, turn on two-step login, and keep everything updated."
- Contact: "We'll reach out within 24 hours to discuss your goals and expectations."
- NOT on this page: malware removal or hacked-site cleanup; SLA or guaranteed uptime; pricing.
- Note page 33663 (/ecommerce-low-cost-maintenance-services/) says "$99 per month"; keep price statements out of the refresh unless the client confirms one current offer.

### 6c. Other service pages
- /wordpress/ (and /wordpress-development): H1 "Harness the Power of WordPress for Your Business". Wording: heading "Protect Your WordPress Website with Advanced Security" and "We help you set up advanced malware scanning and ensure regular security updates."
- /ecommerce-store-takeover/: the only security phrase is "security hardening" in a Fruitful Grind case-study line. No hack or malware services.
- /ai-powered-woocommerce-bug-fix/: no hack or malware wording; FAQ says it follows strict security protocols and advises temporary, revocable credentials.
- /woocommerce-payment-gateway-integration/: PCI fragments quoted in section 1e.

### 6d. Allowed claims vs forbidden
Allowed (page wording supports): Virtina's WordPress maintenance includes backups, core/plugin/theme updates, security scans and updates, malware scan and removal (package table), uptime monitoring; process uses staging, rollback plan, restore-tested backups; updates at least monthly; security updates prioritised; Virtina is a certified WooExpert (page heading "Certified WooExperts"). From brand.md: 1,000+ clients, WooCommerce Expert certification, real-time data backup as a service area, and the 22.5% revenue growth in 9 months (MM-Source) case, which is NOT a security result and must not be used here.
Forbidden / not supported: any Virtina hardening project, hacked-store recovery story, client security result, percentage of sites protected, "zero breaches", uptime SLA, detection time, a specific scanner or WAF product Virtina uses, daily backups without client confirmation, "free cleanup", PCI certification or QSA status (not shown), response-time promises beyond "24 hours" for the package and "24 hours" for the consult. No fake byline (memory rule).

---

## 7. virtina.com URL check (2026-11-06) and real topics

Method: WebFetch (returns content, hides HTTP status and same-host redirects). No curl available, so status codes and redirect behaviour are NOT confirmed. Pre-publish: curl each with redirects not followed (-I, browser UA; virtina.com may return 429 to curl, then retry later).

| URL | Fetched? | Real topic (H1) | Note |
|---|---|---|---|
| /wordpress-support-maintenance/ | content returned | WordPress Maintenance by Certified Experts (page 38710, listed in REST) | Primary CTA target. |
| /website-maintenance/ | content returned | eCommerce Web Services: Maintain, Secure and Speed Up Your Store (page 40127; WP title differs: "Revamp, Design, Build, Maintain") | Platform-agnostic maintenance. |
| /wordpress-development | content returned, but H1/H2s are identical to /wordpress/ ("Harness the Power of WordPress for Your Business") | WordPress services overview | Almost certainly a redirect to /wordpress/. A different page exists at /wordpress/development/ (page 33065, H1 "Add Innovative Features to Your Website With Virtina's WordPress Development Services"). The 2020 post links the no-slash form. Use /wordpress/ or /wordpress/development/ after curl check; never the no-slash form. |
| /ai-powered-woocommerce-bug-fix/ | content returned | AI Powered WooCommerce Bug-Fix: AI-assisted triage and senior-engineer repair for broken WooCommerce stores (page 39979) | Fix-it service. Not security. Link for broken checkout after a failed update. |
| /ecommerce-store-takeover/ | content returned | eCommerce Store Takeover That Fixes What Is Broken, Without Starting Over (page 43504) | Taking over a store from another developer. Not a hack-recovery page. |
| /woocommerce-payment-gateway-integration/ | content returned | WooCommerce payment gateway integration (HPOS and block checkout compatibility) | Link where the post discusses hosted payment fields and PCI scope. |

Also relevant, listed in REST: /ecommerce-low-cost-maintenance-services/ (page 33663), /platforms/woocommerce-development-services/ (page 43604, 301 target per rules file).

---

## 8. Competitor / ranking scan

Not run in this task (scope was the 7 audit points). Rule 4c still requires a real competitor-analysis file before drafting. Search results seen incidentally: ranking-type pages are dominated by vendor sites (swif.ai, colorlib, SolidWP weekly vulnerability reports, security-plugin vendors) and listicles of "43 data points"; many repeat unsourced figures (for example 72.7% malware, 69.6% backdoors attributed to Sucuri via Hostinger, 81% weak passwords). I could not trace those to Sucuri. Sucuri's reports page (fetched) lists a "Customer Security Survey 2026" and a SiteCheck Malware Trends Report 2024 as latest; no 2025 or 2026 hacked-website report with infection-by-CMS figures was found. Do not cite Sucuri figures. Gap everyone leaves: honest "what each layer does NOT cover", the trusted-update-channel attack, and tied-to-store checkout script risk.

---

## 9. Gap, angle, structure suggestion

Gap: ranking pages give tip lists or scary percentages. Few explain (a) that the plugin layer is where 91% of 2025 vulnerabilities sit, (b) that the supply chain is now the attack, so "just update" is incomplete, (c) what each defense does not cover, (d) checkout-specific skimming, (e) honest passkey status in WordPress.

Recommended angle (distinct from 27691's 21-tip list): "What updates, 2FA, and a firewall each leave open" (decision/layers framing, Format D or E-leaning). Thesis: your security is a stack of partial layers; most store owners over-trust one. Keep the 2020 H2 skeleton only if the user insists; the old five H2s (Why important / What compromises / Attacks / Measures / Conclusion) map to: threat now, how stores actually get compromised, the layers table, the minimum routine, after a hack, FAQ. Required by rules: Summary, Introduction, TOC, PAA, Conclusion, FAQ (6 to 8 Q&As), at least 6 H3s, 5 to 10 internal links, max 2 external links (suggest: Patchstack whitepaper and WordPress.org hacked-site FAQ; cite others in prose without links or drop), no competitor domains (Patchstack/Wordfence/Sucuri are security vendors, not eCommerce platform competitors; still, only 2 external links allowed), no em dashes, no "our guide to" framing.

Old-post claims to retire or correct (audit):
- "41% of WP sites are hacked due to security flaws on the hosting platform - WPWhiteSecurity": unsourced, no link, vendor. Cut.
- "57% of WordPress users still use PHP 5.6 or below": 2020 figure, obsolete. Cut.
- "WordPress core is entirely secure in itself": too strong; core had 6 low-priority vulnerabilities in 2025 and 12 fixes in 7.1.4. Rephrase.
- "RFI is the most common threat to any WordPress site": unsupported. Patchstack's most-exploited class is Broken Access Control. Cut.
- "Always opt for dedicated servers": absolute, unsupported.
- "SSL costs $80 to $100 a year": outdated as a blanket claim (free certificates exist; I did not fetch a source, so just remove the price).
- "Add a security question to your login": contrary to NIST direction. Cut.
- "Remove the WordPress version": minor, weak value. Cut or hedge.
- "Google Authenticator plugin": name a category (app-based 2FA), not a product.
- "Plugins like WordFence & Sucuri are the best gatekeepers": unsupported superlative and vendor pitch. Cut.
- "Auto Update promptly updates you": core-only nuance missing.
- DDoS "otherwise harmless": questionable; cut or add source.
- PCI paragraph says PCI "encrypts" data: PCI is a standard, not a technology. Rewrite.
- "Pay the hackers to regain access": no sourcing; reframe as ransomware only if sourced (Verizon 2026: 48% of breaches involve ransomware: stat is about breaches generally, not WordPress).

Semantic term list (10 to 15 for the creator): vulnerability disclosure, virtual patching, supply-chain compromise, credential stuffing, account takeover, broken access control, WAF, file integrity monitoring, least privilege, application passwords, passkeys/WebAuthn, TOTP, staging site, rollback plan, PCI payment-page scripts, hosted payment fields, skimmer, SFTP, wp-config, auto-updates, restore test, Search Console security issues.

---

## 10. Unverified or cut list (do not publish without re-check)

Cut / unverified at source:
- All Wordfence numbers (Q4 2025, Q2 2026, 2024 annual, 2024 supply-chain details, ShapedPlugin, PRISM): pages blocked, search text only.
- Sucuri figures (72.7%, 69.6%, 81%, ">95% of hacked CMS"): trace to aggregators; no primary report found.
- Verizon 2025 edition figures (22% credential, 20% exploitation, 88% basic web app): vendor summaries only; the 88% was not found anywhere. Verizon 2026 page figures (31%, 48%) are read from the page but the report itself was not opened.
- Patchstack 2024 baseline 7,966: secondary only.
- Essential Plugin install/site counts (70,000, 400,000, 20,000): conflicting; dates are single-source (Anchor Host).
- Smart Slider CVE-2026-34424 and the "6 hours" claim: second-hand via The Hacker News/Nextend relay; Patchstack and Nextend pages not opened.
- Gravity Forms affected version numbers (2.9.11.1): conflicting reports; Patchstack names 2.9.12 as reported and 2.9.13 as the fix.
- FunnelKit "3 of 1,300 sites compromised": relayed only.
- PCI requirement numbers 6.4.3 and 11.6.1: vendor sources only (date and Req 6 note confirmed by PCI SSC blog).
- WordPress "Enable auto-updates" toggle introduced in 5.5: background knowledge.
- WordPress user-role least-privilege specifics: not in fetched docs.
- PHP supported-version status: not checked.
- NIST 800-63B-4 passkey mapping to AAL levels from vendor blogs: cut; only the fetched NIST text (syncable permitted at AAL2, not AAL3) is used.
- Gov-edge-blocked: CISA page 404; Google Search Central hacked-site pages 404 (not edge-block, but unreachable): no figures from either.
- Part of make.wordpress.org/core page unread (last ~37,000 characters) and NIST page (last ~189,000): absence of passkey/2FA mentions applies to the portions read only.

Source conflicts:
- Plugin share of vulnerabilities: Patchstack 91% vs other outlets 92% and 96 to 97% (counting difference). Use Patchstack.
- Backups: Virtina FAQ says daily, package table says weekly cloud backup.
- WordPress.org backup guidance says nothing about test restores; Virtina's maintenance page does. Do not attribute test-restore advice to WordPress.org.

---

## 11. Source list (fetched unless marked)

- https://patchstack.com/whitepaper/state-of-wordpress-security-in-2026/ (2026-02-25)
- https://patchstack.com/articles/critical-malware-found-in-gravityforms-official-plugin-site/ (2025-07-11)
- https://sansec.io/research/funnelkit-woocommerce-vulnerability-exploited (2026-05-14)
- https://anchor.host/someone-bought-30-wordpress-plugins-and-planted-a-backdoor-in-all-of (2026)
- https://thehackernews.com/2026/04/backdoored-smart-slider-3-pro-update.html (2026-04-10)
- https://www.imperva.com/blog/2025-imperva-bad-bot-report-how-ai-is-supercharging-the-bot-threat/ (2025-04-15)
- https://www.verizon.com/business/resources/reports/dbir/ (2026 edition summary)
- https://top10.owasp.org/2025
- https://blog.pcisecuritystandards.org/just-published-pci-dss-v4-0-1 (2024-06-11)
- https://pages.nist.gov/800-63-4/sp800-63b.html (page timestamp 2025-08-26)
- https://fidoalliance.org/passkeys/
- https://wordpress.org/download/releases/ ; https://wordpress.org/news/category/releases/ ; https://wordpress.org/news/2026/10/wordpress-7-1-4/ ; https://wordpress.org/news/2026/05/armstrong/
- https://make.wordpress.org/core/2025/02/17/wordpress-6-8-will-use-bcrypt-for-password-hashing/
- https://developer.wordpress.org/advanced-administration/upgrade/upgrading/ ; .../security/ ; .../security/hardening/ ; .../security/backup/
- https://wordpress.org/support/article/faq-my-site-was-hacked/
- https://wordpress.org/plugins/two-factor/ ; https://wordpress.org/plugins/two-factor-provider-webauthn/ ; https://wordpress.org/plugins/woocommerce/
- https://developer.woocommerce.com/category/releases/ ; https://developer.woocommerce.com/2026/11/04/woocommerce-11-2-2/ ; https://woocommerce.com/document/woocommerce-security/
- Virtina: /wordpress-support-maintenance/, /website-maintenance/, /wordpress/, /wordpress/development/, /wordpress-development, /ai-powered-woocommerce-bug-fix/, /ecommerce-store-takeover/, /woocommerce-payment-gateway-integration/, /woocommerce-security/, /secure-your-woocommerce-site-post-migration/, /magento-security-tips/, /ecommerce-low-cost-maintenance-services/, /woocommerce-bug-fix-guide/; REST: posts?search=security, search?search=wordpress security, pages?search=security
- Seen in search only, not fetched: Wordfence posts (2024-06, 2026-02, 2026-06, 2026-07, 2026-09), TechCrunch 2026-04-14 Essential Plugin, TechRadar/SC World FunnelKit coverage.
