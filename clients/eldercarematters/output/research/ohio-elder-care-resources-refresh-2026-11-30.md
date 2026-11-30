---
title: Ohio Elder Care Resources Refresh, Verification of the 9 Resources in the 2021 Post
client: eldercarematters
date: 2026-11-30
topic: Verify the 9 resources in "9 Elder Care Resources To Help Ohio Seniors" are current in 2026
audience: Adult children (and older adults) in Ohio looking for public elder care help
stage: research
slug: ohio-elder-care-resources-refresh
---

# Research Notes: Ohio Elder Care Resources Refresh

Target: https://eldercarematters.com/9-elder-care-resources-to-help-ohio-seniors/ (published 2021-05-19, title and meta updated 2026-11-27, body still 2021). Query goal: "resources for aging adults" (position ~11).
All sources accessed 2026-11-30 unless stated. Status: RESEARCH ONLY, nothing published.

## 0. Files read first
Master manual, conversational voice, ECM MUST-FOLLOW-RULES.md, style/voice.md, audience.md, brand.md. Key limits applied: no Medicaid asset or income figures, no unsourced cost figures, Medicare does not pay custodial care, no named-provider recommendations, no em dashes, no "our guide" framing.

## 1. Fetch limitations (read before trusting the table)
- **aging.ohio.gov returns HTTP 404 to the automated fetcher on EVERY path tried**, including the homepage, which web search shows is live (new URL structure under /about-us/, /care-and-living/, /help-center/). Treat as bot-blocking, not as dead. The pages themselves were NOT read. Facts below marked "ODA PDF" come from official PDFs on dam.assets.ohio.gov, which DID fetch.
- 403 (blocked) to the fetcher: acl.gov/programs, aarp.org/ohio, help4seniors.org (all paths), payingforseniorcare.com, census.gov, cms.gov contact pages.
- Connection refused: codes.ohio.gov (one attempt), ohioattorneygeneral.gov. "Request Rejected" (WAF): aps.jfs.ohio.gov. web.archive.org is not fetchable here.
- Items marked **[search-snippet only]** rest on search result summaries, not a page I read. A human should open them in a normal browser before publish.

## 2. Resource-by-resource verification table

| # | 2021 resource | 2021 link | Status 2026 | What is verified (source) | Action |
|---|---|---|---|---|---|
| 1 | Ohio Department of Aging | aging.ohio.gov/wps/portal/gov/aging/home | **Link dead (old portal path 404s).** Agency is live under new URL structure. | Agency exists; serves Ohioans 60+; new paths include /care-and-living/get-help and /about-us/... [search-snippet only]. Statewide AAA line and 12-AAA structure confirmed in ODA PDF (see #2). Department phone is **conflicting**: 1-800-266-4346 (secondary sites) vs 614-466-5500 (Supreme Court of Ohio guide, Mon-Fri 8-5). Neither confirmed on an ODA page. | REPLACE link with `https://aging.ohio.gov/` (live per search, not fetchable). Do not print a department phone. |
| 2 | Area Agencies on Aging | aging.ohio.gov/wps/portal/.../area-agencies-on-aging | **Link dead (old path 404s). Content still correct.** | 12 AAAs (11 regions, region 10 split into 10A and 10B). Statewide line 1-866-243-5678 "to be connected to the agency serving your community." Regional table with phones, revised 3/23/2026. (ODA AAA map PDF) | KEEP, fix link, add the 866 number and "Find Your Area Agency on Aging" map PDF. |
| 3 | AARP | aarp.org | Not verified (403). AARP is on ECM's approved-source list. | Nothing fetched. | KEEP as general link only if wanted. Do not add an AARP Ohio phone or membership-age claim (unverified). |
| 4 | "Ohio Elderly Service Program" | payingforseniorcare.com/ohio/elderly-services-program | **Misleading as written.** Real name is **Elderly Services Program (ESP)**. It is NOT statewide. Link is a third-party site (403 to fetcher). | ESP is a non-Medicaid program, contact is the Council on Aging of Southwestern Ohio, 513-721-1025 (caregiver.org Ohio page, fetched). Covers **Butler, Clinton, Hamilton, Warren** counties, levy-funded, run by Council on Aging of Southwestern Ohio [search-snippet only, help4seniors.org pages]. Clermont County has its own separate levy program [search-snippet only]. Rule on paying family caregivers conflicts across sources (spouses excluded in both; POA holders excluded in one). New cost-share model effective 2025-10-01 [search-snippet only]. | REWRITE (see edits). Do not claim it helps people "who don't qualify for Medicaid" statewide. Do not state eligibility details. Link help4seniors.org (not fetchable, confirm in browser). |
| 5 | Administration for Community Living | acl.gov/programs | Link blocked (403), agency still operating. Reorganization pending. | Eldercare Locator page (fetched) says it is "a public service of the Administration for Community Living," page modified 03/02/2026. Secondary source (Civil Service Archive, updated 2026-07-28): Congress declined the 2025 plan to dissolve ACL, but FY2027 budget renewed the proposal. ACL could be renamed or merged. | REPLACE with Eldercare Locator (more actionable, phone-based). Mention ACL by name once only. |
| 6 | Council on Aging | help4seniors.org/About/ | **Mislabeled.** help4seniors.org is the **Council on Aging of Southwestern Ohio**, the AAA for Region 1 only (Butler, Clermont, Clinton, Hamilton, Warren). It is not a statewide organization. | Name, counties, address, phones 1-800-252-0155 and 513-721-1025, site help4seniors.org (ODA AAA map PDF, revised 3/23/2026). | REMOVE as a separate numbered item. Fold into #2 as the Region 1 example and into the ESP item. |
| 7 | Golden Buckeye | aging.ohio.gov/wps/portal/.../learn-about-golden-buckeye | **Link dead (old path 404s). Program is live.** | Eligible: Ohio residents 60+, or residents 18-59 with a disability (OAC 173-6-02, current version eff. 2017-01-01, via Cornell LII, fetched). Free: ORC 173.06 says ODA bears program costs [search-snippet only]. Cards are no longer mailed at 60. Apply at a sign-up site (most libraries and senior centers) with Ohio driver license or state ID, or online at aging.ohio.gov/getgbc [search-snippet only]. Discounts are set by each business. OAC 173-6-03 (enrollment) has a version dated 2026-10-01 that mentions automatic enrollment, not read in full. | KEEP, rewrite. New URL (search result): `https://aging.ohio.gov/about-us/learn-about-golden-buckeye/get-a-golden-buckeye-card-1/get-a-golden-buckeye-card-1`. Add the 18-59 disability line. Say "register" is now "sign up at a library or senior center" but tell readers to check current steps. |
| 8 | Elder Law Attorney (Ohio NAELA) | ohionaela.org | **Live.** | Ohio NAELA, "a state chapter of the National Academy of Elder Law Attorneys," has a "Find an Ohio Elder Law attorney" directory, footer 2026 (ohionaela.org, fetched). No certification claim on the page. | KEEP. Keep the ECM `/elder-law-attorneys/` link (verified real directory category, title "Find Experienced Elder Law Attorney and Lawyer"). Keep Medicaid questions routed to an attorney. |
| 9 | ElderCareMatters.com | eldercarematters.com | Live (own site). | Self-referential. | KEEP but move to the end as the "how this site helps" CTA, not a numbered "resource." See the editorial flag in section 5. |

Also checked: the 2021 stat "by 2025, more than 1 in 4 Ohioans will be 60+" still appears on the linked Scripps (Miami University) page as a projection (page read 2026-11-30). A newer Ohio State chartbook (Nov 2025) moves the "1 in 4" milestone to 2030 [search-snippet only]. 2025 is now past, so the sentence is stale as written.

## 3. Findings by topic (with what to say)

**PASSPORT (suggested addition).** Official ODM/ODA fact sheet dated September 2025 (fetched): eligibility is meeting Medicaid financial criteria as decided by the county Job and Family Services office, a nursing facility level of care, and age 60 or older. Ohio Department of Medicaid is the administrative agency, Ohio Department of Aging is the operating agency, and AAAs provide case management. To request: form ODM 02399 to the county JFS, or the Ohio Benefits portal, or 1-844-644-6582. Services include home delivered meals, personal care aide, homemaker, adult day health, home modification, out-of-home respite. Do NOT print any Medicaid income or asset number (YMYL rule). Note: waiver slots can be limited and a waitlist may apply [search-snippet only].

**Ohio Home Care Waiver (note only).** Separate Ohio Department of Medicaid program for people under 60 with disabilities [search-snippet, ODM sheet, 2023]. Not for the target reader. Skip in the post.

**Long-Term Care Ombudsman (suggested addition).** Official ODA brochure (fetched): Office of the State Long-Term Care Ombudsman is a program of the Ohio Department of Aging, phone 1-800-282-1206, OhioOmbudsman@age.ohio.gov, Ombudsman.Ohio.gov. Services are free. Helps with concerns in nursing homes, assisted living and home care. Twelve regional offices. Information stays private and the ombudsman acts with your consent.

**OSHIIP (suggested addition).** Official OSHIIP fact sheet (2025 data, published 2026-03, fetched): Ohio's State Health Insurance Assistance Program, run by the Ohio Department of Insurance, since 1992. Hotline 800-686-1578, insurance.ohio.gov/oshiip. Free, objective Medicare information and counseling. Serves people 65+, people under 65 on Medicare due to disability, caregivers, and pre-retirees. Helpful framing for ECM: it explains Medicare, which does not cover long-term custodial care (ECM guardrail).

**Adult Protective Services (alternate).** Statewide hotline 1-855-644-6277 (1-855-OHIO-APS), 24/7, online report at aps.jfs.ohio.gov, anonymous reports go by phone; serves age 60+ [search-snippet only, several county sites]. aps.jfs.ohio.gov rejected the fetcher. Use only if a human confirms the number in a browser.

**Eldercare Locator (replaces ACL).** Fetched live: phone 1-800-677-1116, call or text, live chat, email eldercarelocator@usaging.org, hours not listed on the page, page last modified 03/02/2026. ECM brand.md already names it as an approved CTA.

**211 (alternate).** Ohio Department of Children and Youth is funding expansion to all 88 counties by June 2026 (United Way of Greater Cleveland, 2026-04-21, fetched). Spectrum News (2026-04-25, fetched) says dial 211 or 1-888-OHIO-211 and that 30 more counties were added. No source confirms the rollout is fully complete. Do not say "every Ohio county" without a human check at 211oh.org.

**Ohio Benefits (not verified).** benefits.ohio.gov returned 404 to the fetcher. Only the PASSPORT fact sheet names the "Ohio Benefits Self Service Portal." Do not link the portal URL until confirmed.

## 4. Exact edits

Format: [REPLACE] old with new. [ADD] new text. [REMOVE]. Suggested copy follows ECM voice (second person, no em dashes, Title Case headings). All numbers come from the register in section 6.

**E1 [REPLACE] Intro stat paragraph.**
Old: the sentence projecting that by 2025 more than 1 in 4 Ohio residents will be 60 or older.
New: "Ohio's older population keeps growing. Researchers at Miami University's Scripps Gerontology Center projected that more than 1 in 4 Ohioans would be 60 or older by 2025. A newer state chartbook moves that mark to 2030." Human must open the Ohio State chartbook (https://grc.osu.edu/sites/default/files/2025-12/2023_OMAS_Older_Ohioans_Chartbook__FINAL_11.4.25.pdf.pdf) to confirm before using the second sentence. If not confirmed, cut it and keep only the first sentence, labeled as a projection. Keep the Scripps link.

**E2 [REPLACE] Resource 1, Ohio Department of Aging.**
New: "The Ohio Department of Aging serves Ohioans 60 and older and their families. It funds the 12 Area Agencies on Aging and runs programs like PASSPORT, the Golden Buckeye Card, and the Long-Term Care Ombudsman. Start at aging.ohio.gov." Link: https://aging.ohio.gov/ (no phone).

**E3 [REPLACE] Resource 2, Area Agencies on Aging.**
New: "Ohio has 12 Area Agencies on Aging, and one covers every county. Call 1-866-243-5678 and you will be connected to the agency serving your community. Your local agency is the front door to home delivered meals, caregiver support, and help applying for programs like PASSPORT. Services and waitlists differ by region, so ask what is open now." (Home delivered meals and caregiver support confirmed generally by ODA site summary [search-snippet only]; confirm wording on the AAA page in a browser.) Link the AAA map PDF: https://dam.assets.ohio.gov/image/upload/aging.ohio.gov/AAA-map.pdf (fetched, revised 3/23/2026). Optional example, Hypothetical framing not needed: name the Region 1 agency's number (1-800-252-0155) only if the post keeps a regional example.

**E4 [REPLACE] Resource 4, "Ohio Elderly Service Program".**
New heading: "Elderly Services Program (Southwest Ohio Only)". New text: "If you live in Butler, Clinton, Hamilton, or Warren County, a local senior services levy funds the Elderly Services Program, run by the Council on Aging of Southwestern Ohio. It is a non-Medicaid program that helps older adults stay at home. It is not available statewide. Call 513-721-1025 to ask whether you qualify, and ask about current costs and any waitlist. If you live elsewhere, call your Area Agency on Aging and ask what local levy or county programs exist." Remove the link to payingforseniorcare.com, link help4seniors.org instead (human to confirm in browser). Do not state eligibility, income rules, or who can be paid. Do not describe cost sharing in numbers.

**E5 [REPLACE] Resource 5, ACL, with Eldercare Locator.**
New heading: "Eldercare Locator". New text: "The Eldercare Locator is a free public service of the federal Administration for Community Living. Call or text 1-800-677-1116, or search by ZIP code online, to find local help for older adults and their families anywhere in the U.S." Link: https://eldercare.acl.gov/ (fetched, live). Note to editor: ACL's future is under federal budget debate (Civil Service Archive, 2026-07-28). Re-check this entry at the next refresh.

**E6 [REMOVE] Resource 6, "Council on Aging."** Merge into E3 and E4 as above.

**E7 [REPLACE] Resource 7, Golden Buckeye.**
New: "The Golden Buckeye Card gives discounts at businesses that choose to take part, plus discounts at Ohio State Parks. You qualify if you are an Ohio resident age 60 or older, or an Ohio resident 18 to 59 with a disability. The card is free. Sign up at most public libraries and senior centers, and bring your Ohio driver license or state ID. Each business sets its own discount, so ask before you buy." Link: the new ODA page above. Keep "ask at sign-up how the process works now," because enrollment rules were revised effective 2026-10-01. State park discount: sourced to OAC description only [search-snippet], so soften or cut if not confirmed.

**E8 [KEEP] Resource 8, elder law attorney.** Update only the lead-in to: "For Medicaid planning, long-term care, and legal questions, an elder law attorney can look at your family's facts. Ohio NAELA, a state chapter of the National Academy of Elder Law Attorneys, has a directory." Keep the `/elder-law-attorneys/` ECM directory link. Add the standing line that Medicaid eligibility and look-back questions go to a licensed elder law attorney.

**E9 [ADD] Three new resources (order by usefulness).**
1. PASSPORT. "PASSPORT is a Medicaid program that pays for services at home, such as home delivered meals, personal care, and adult day health, for older Ohioans who need nursing home level care. You must be 60 or older, meet a nursing facility level of care, and meet Medicaid financial rules, which your county Job and Family Services office decides. Ask your Area Agency on Aging to walk you through it, or call 1-844-644-6582." Source: ODA/ODM fact sheet, Sept 2025. Link: fact sheet PDF https://dam.assets.ohio.gov/image/upload/medicaid.ohio.gov/Families%2C%20Individuals/Programs/Waivers/HCBSWaivers/ProgramInformation/PASSPORT.pdf (fetched). No dollar or asset figures. Route financial eligibility questions to an elder law attorney.
2. Long-Term Care Ombudsman. "If your parent lives in a nursing home or assisted living, or gets home care, and something is wrong, call the State Long-Term Care Ombudsman at 1-800-282-1206. The service is free and private, and an ombudsman acts only with your consent." Link: https://www.Ombudsman.Ohio.gov (listed in the official brochure, not fetched). Source: ODA brochure (fetched).
3. OSHIIP. "OSHIIP, the Ohio Senior Health Insurance Information Program, gives free, unbiased Medicare counseling by phone and at events. Call 800-686-1578. It helps you compare plans and understand what Medicare covers, which does not include long-term custodial care." Link: https://insurance.ohio.gov/oshiip (printed on the official fact sheet; the page itself was not fetchable).
Note: the post title says "9." Adding 3 and removing 1 (E6) and merging ACL gives 10 entries, or restructure. Recommend retitling the H1 only after the user decides (see section 5), and re-check the 2026-11-27 title and meta.

**E10 [ADD] Optional alternates if the user wants a final "If You Suspect Abuse or Need Help Now" block:** APS 1-855-644-6277 and 211 / 1-888-OHIO-211, both only after a human confirms numbers in a browser (APS site rejected the fetcher, 211 rollout completeness unconfirmed).

**E11 [ADD] Update date.** Add a visible "Updated [publish date]. Checked against Ohio Department of Aging and Ohio Department of Insurance materials." Only after the above is confirmed. Do not change the date cosmetically.

## 5. Flags for the orchestrator and user (blocking or decision items)

1. **External-link rule conflict.** MUST-FOLLOW-RULES section 6 allows at most 2 external links per post. A resource roundup needs about 8 to 10 official links. The live 2021 post already breaks this. Decision needed: grant an exception for this post only, or strip links to name-and-phone-only text. Do not publish until decided.
2. **Required sections.** Section 1 of the rules requires H2s: Introduction, People Also Ask (3 to 4), Conclusion, and an accordion FAQ (5 to 8). The 2021 post has none (headings found: Related Guides, Ready to find elder care matters, Visit ElderCareMatters.com). The refresh needs all four plus 1,500 to 2,400 words, Title Case H2s, a checklist before the close, and 5 to 8 internal links (3+ directory categories, 2+ earlier blog posts, permalinks resolved by the orchestrator).
3. **Geographic scope.** audience.md says "National, US only, no state-specific content unless asked." This post is Ohio-specific by design and ranks for a generic query. Keep Ohio (the user asked for a refresh), but consider a short note that most states have equivalents, and the Eldercare Locator covers the whole U.S.
4. **Byline and conflict of interest.** The 2021 post is written by an Ohio elder law attorney (Gregory Port) whose firm is a paid ECM listing and is linked in the body (fetch summary). Do not invent or change the byline. Decide whether to keep the original byline with the date it was written, disclose the listing relationship, and have a human review the refreshed text before it carries the same name.
5. **Resource 9 and brand rules.** A numbered "resource" that is ECM itself reads as self-promotion. Move to the conclusion as a plain pointer to the elder law, care management and home care directory pages (verified real categories per the rules: /elder-law-attorneys/, /care-management/, /home-care-providers/).
6. **Old URLs.** All five legacy aging.ohio.gov URLs in the live post returned 404 to the fetcher and the search index lists the site under a new structure. Treat all five as dead until a human opens them. This is a visible quality problem for the post today.
7. **Stat in intro.** See E1. The "by 2025" claim is now a past-tense projection. Do not repeat it as a future fact.
8. **YMYL.** No Medicaid income, asset, look-back or waitlist-length figure appears in the suggested copy. No cost figure appears. If the user wants ESP or Golden Buckeye costs, a dated source is required.

## 6. Claim-to-source register

| # | Claim | Source URL | Source date | Accessed | Confidence | Caveat |
|---|---|---|---|---|---|---|
| C1 | Ohio has 12 Area Agencies on Aging (regions 1-9, 10A, 10B, 11) | https://dam.assets.ohio.gov/image/upload/aging.ohio.gov/AAA-map.pdf | Revised 2026-03-23 | 2026-11-30 | High | Primary, PDF fetched |
| C2 | Statewide number 1-866-243-5678 connects you to your AAA | same | 2026-03-23 | 2026-11-30 | High | Primary |
| C3 | Council on Aging of Southwestern Ohio = Region 1 (Butler, Clermont, Clinton, Hamilton, Warren), 1-800-252-0155, 513-721-1025, help4seniors.org | same | 2026-03-23 | 2026-11-30 | High | Primary |
| C4 | PASSPORT eligibility: Medicaid financial criteria set by county JFS, nursing facility level of care, age 60+ | https://dam.assets.ohio.gov/image/upload/medicaid.ohio.gov/Families%2C%20Individuals/Programs/Waivers/HCBSWaivers/ProgramInformation/PASSPORT.pdf | Sept 2025 | 2026-11-30 | High | Primary, PDF fetched. One ODM chart says 60-64 requires a disability, not on this sheet. Do not state it. |
| C5 | PASSPORT: ODM administrative agency, ODA operating agency, AAAs do case management | same | Sept 2025 | 2026-11-30 | High | Primary |
| C6 | Request PASSPORT via form ODM 02399 to county JFS or Ohio Benefits portal, or 1-844-644-6582 | same | Sept 2025 | 2026-11-30 | High | Primary |
| C7 | PASSPORT services include home delivered meals, homemaker, personal care aide, adult day health, home modification, out-of-home respite | same | Sept 2025 | 2026-11-30 | High | Primary |
| C8 | State LTC Ombudsman is an ODA program, 1-800-282-1206, OhioOmbudsman@age.ohio.gov, Ombudsman.Ohio.gov, free, private | https://dam.assets.ohio.gov/image/upload/v1742216742/aging.ohio.gov/Ombudsman/Ombudsman_Brochure_-_State.pdf | Upload path suggests 2025-03 (v1742216742 is a unix-style version stamp) [unverified date] | 2026-11-30 | High | Primary, fetched |
| C9 | Ombudsman covers home care, assisted living, nursing homes; 12 regional offices | same | same | 2026-11-30 | High | Brochure says LTC services wherever you live; AG page (search) lists the three settings |
| C10 | OSHIIP: run by Ohio Dept of Insurance, since 1992, hotline 800-686-1578, free, objective Medicare counseling | https://content.govdelivery.com/attachments/OHINSUR/2026/03/26/file_attachments/3597215/OSHIIP%20Fact%20Sheet%202025.pdf | 2026-03-26 | 2026-11-30 | High | Primary, fetched. "Ohio Department of Insurance" named on the sheet. Website insurance.ohio.gov/oshiip printed on the sheet, page not fetchable (404 to fetcher on a guessed path). |
| C11 | OSHIIP serves 65+, under-65 disabled Medicare enrollees, caregivers, pre-retirees | same | 2026-03-26 | 2026-11-30 | High | Primary |
| C12 | Eldercare Locator: 1-800-677-1116, call or text, public service of ACL, page last modified 2026-03-02 | https://eldercare.acl.gov/ | 2026-03-02 | 2026-11-30 | High | Primary, fetched |
| C13 | ACL reorganization proposed, not adopted by Congress as of July 2026, FY2027 budget renews proposal | https://civilservicearchive.org/update/480 | Updated 2026-07-28 | 2026-11-30 (search summary) | Low-Medium | Secondary, not fetched. For editor awareness only, do not publish. |
| C14 | Golden Buckeye eligibility: Ohio residents 60+, or 18-59 with a disability | https://law.cornell.edu/regulations/ohio/Ohio-Admin-Code-173-6-02 | Version eff. 2017-01-01 | 2026-11-30 | High | Fetched. Cornell mirrors OAC. |
| C15 | Golden Buckeye costs the holder nothing (ODA bears program costs) | https://codes.ohio.gov/ohio-revised-code/section-173.06 | n/a | 2026-11-30 | Medium | [search-snippet only]. Confirm text in browser before saying "free" prominently. |
| C16 | Cards no longer mailed at 60, sign up at libraries and senior centers with Ohio ID; apply online at aging.ohio.gov/getgbc | https://aging.ohio.gov/about-us/learn-about-golden-buckeye/get-a-golden-buckeye-card-1/get-a-golden-buckeye-card-1 | undated | 2026-11-30 (search summary) | Medium | [search-snippet only]. Page 404s to fetcher. OAC 173-6-03 version dated 2026-10-01 discusses automatic enrollment, not read. |
| C17 | Discounts set by each participating business | https://aging.ohio.gov/about-us/learn-about-golden-buckeye/where-to-use-your-card-1 | undated | 2026-11-30 (search summary) | Medium | [search-snippet only] |
| C18 | Elderly Services Program is levy-funded, run by Council on Aging of Southwestern Ohio in Butler, Clinton, Hamilton, Warren counties | https://www.help4seniors.org/about/funding/tax-levies | undated | 2026-11-30 (search summary) | Medium | [search-snippet only]. help4seniors.org returns 403 to the fetcher. |
| C19 | ESP is a non-Medicaid program for staying at home, contact 513-721-1025 | https://www.caregiver.org/connecting-caregivers/services-by-state/ohio/ | undated (copyright 2026 only) | 2026-11-30 | Medium-High | Fetched. Page does not name counties. |
| C20 | Clermont County runs its own senior levy program, not administered by COA | help4seniors.org pages via search | undated | 2026-11-30 | Low-Medium | [search-snippet only]. Omit from post unless confirmed. |
| C21 | Ohio NAELA is a state chapter of NAELA with a "Find an Ohio Elder Law attorney" directory | https://ohionaela.org/ | 2026 footer | 2026-11-30 | High | Fetched. No certification claim on page. |
| C22 | ECM /elder-law-attorneys/ is a real directory category | https://eldercarematters.com/elder-law-attorneys/ | n/a | 2026-11-30 | High | Fetched, page title confirmed |
| C23 | Scripps projects more than 1 in 4 Ohioans will be 60+ by 2025 | https://miamioh.edu/cas/academics/centers/scripps/research/ohio-population/index.html | undated | 2026-11-30 | High as a projection only | Fetched. Now stale in tense. |
| C24 | Newer Ohio State chartbook projects 1 in 4 Ohioans 60+ by 2030 | https://grc.osu.edu/sites/default/files/2025-12/2023_OMAS_Older_Ohioans_Chartbook__FINAL_11.4.25.pdf.pdf | 2025-11-04 (file name) | 2026-11-30 (search summary) | Low-Medium | [search-snippet only]. Not opened. |
| C25 | Ohio APS hotline 1-855-644-6277 (1-855-OHIO-APS), 24/7, serves age 60+ | https://aps.jfs.ohio.gov/ | undated | 2026-11-30 (search summary) | Medium | Site rejected the fetcher. Numbers repeated on several county sites. |
| C26 | 211 expanding to all 88 Ohio counties by June 2026, funded by Ohio Department of Children and Youth | https://www.unitedwaycleveland.org/211-is-expanding-to-reach-every-ohioan-with-100-statewide-coverage/ | 2026-04-21 | 2026-11-30 | Medium-High | Fetched. Completion not confirmed. |
| C27 | Dial 211 or 1-888-OHIO-211; 30 more counties added | https://spectrumnews1.com/oh/columbus/news/2026/04/24/ohio-211-statewide-expansion | 2026-04-25 | 2026-11-30 | Medium | Fetched. Secondary news report. |
| C28 | ODA department phone | not established | n/a | 2026-11-30 | Unverified | 1-800-266-4346 vs 614-466-5500 conflict. Omit. |
| C29 | AARP offers Ohio-specific services, membership age, phone | https://www.aarp.org/ | n/a | 2026-11-30 | Unverified | 403 to the fetcher. Omit specifics. |
| C30 | Original post lists nine resources, links, 2021-05-19 date, Ohio elder law attorney author | https://eldercarematters.com/9-elder-care-resources-to-help-ohio-seniors/ | 2021-05-19 | 2026-11-30 | High | Fetched via summarizer, not raw HTML. Exact link list from that summary. A human should view source before editing. |

## 7. Competitive and angle notes (light)
No SERP scan was run for "resources for aging adults" (not requested). Gap that ECM can fill from this research: the old post is a list of names, while a real Ohio family needs "who to call first, in what order." Suggested spine: (1) call your AAA, (2) ask about PASSPORT and any local levy program, (3) get Medicare questions answered free through OSHIIP, (4) know the Ombudsman if care goes wrong, (5) see an elder law attorney before moving assets. This gives AEO-friendly question H2s (for example, "Who Do I Call First for Elder Care Help in Ohio?") without inventing facts.

## 8. What I could not find
- Any readable aging.ohio.gov page (all 404 to the fetcher), so ODA's own current wording, department phone, and Golden Buckeye steps are search-snippet level.
- Official ESP eligibility, current cost sharing, or county list on a page I could open.
- Whether payingforseniorcare.com's ESP page is current (403, third-party, not an approved ECM source type).
- A 2025 measured share of Ohioans age 60+.
- AARP Ohio details, Ohio Benefits portal URL, and APS page text.

## 9. Pre-publish blockers (Gate summary, master manual section 17)
NOT READY FOR PUBLICATION until: (a) a human opens every URL in section 4 in a browser (Gate 2); (b) external-link exception decided (flag 1); (c) required ECM sections, word count, and internal links added and resolved (Gate 3, flag 2); (d) byline and listing-relationship decision made (Gate 10, flag 4); (e) conflicting phone numbers and unverified items removed or confirmed (Gate 1).
