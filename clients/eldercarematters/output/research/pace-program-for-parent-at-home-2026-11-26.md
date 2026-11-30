---
title: "What Is PACE, and Could It Help Your Parent Stay at Home?"
client: eldercarematters
date: 2026-11-26
topic: PACE (Program of All-Inclusive Care for the Elderly) as an in-between option for a parent who needs a lot of care but wants to stay home
audience: Adult child (45-65) making care decisions for a parent; US national; no state-specific content
stage: research
slug: pace-program-for-parent-at-home
---

# Research notes: PACE for a parent who wants to stay home

Checked-as-of date for all sources: 2026-11-26. Read per master manual (v1.1), blog standard, ECM MUST-FOLLOW-RULES, voice.md, audience.md, brand.md and the 2026-11-18 question bank.

## 1. Topic and why (gap evidence)

**Working title:** What Is PACE, and Could It Help Your Parent Stay at Home?
**Family question behind it:** "Mom needs more help than I can give, she refuses to move, and she can't afford round-the-clock aides. Is there anything between home care and a nursing home?"
**Intent:** informational, with a decision-stage bent. Article type is an "options and eligibility explainer": what it is, who qualifies, how to check, what to ask, who to call. It is not a cost guide, so no dollar figures.
**Question-bank origin:** the 2026-11-18 bank lists "What is PACE and who qualifies? (state variation, general). Corpus: check." as an open candidate.

### Corpus checks (all done 2026-11-26)
- Corpus title list (`ecm_corpus_titles_2026-11-18.json`): no title contains PACE or "Program of All-Inclusive Care".
- Live REST search `?search=PACE` and `?search=Program of All-Inclusive Care`: no post is about PACE. Results were unrelated posts, a fuzzy match on "pace".
- Closest live post 1, "Adult Day Care 101" (https://eldercarematters.com/adult-day-care-for-elderly/, id 283698). It has one H3, "Medicaid and PACE", with five sentences. They say PACE is a combined Medicare and Medicaid program, that it delivers services mainly in an adult day health center, that it is not available everywhere, and that a Medicaid HCBS waiver cannot be used at the same time. No eligibility walk-through, no enrollment steps, no questions to ask. Angle is adult day centers, so it does not overlap.
- Closest live post 2, "Does Medicare Cover Memory Care?" (https://eldercarematters.com/does-medicare-cover-memory-care/, id 284668). H2s are about Medicare, Medicare Advantage, Medicaid, VA, long-term care insurance and paying for memory care. PACE is never mentioned. It does cover the GUIDE dementia program, which is a different program.
- Also checked: "How to Make Aging in Place Work" (id 267978): no mention of PACE or all-inclusive care. "Memory Care vs. Assisted Living" (283778) surfaced in the search, but only as a fuzzy hit.
- Already-done topics list: PACE is not on it. Death/grief and the word "dies" are avoided.
- **Gap statement:** ECM has no page that explains what PACE is, who qualifies, why it isn't available everywhere, and how a family finds out. That fits brand theme 2 ("What Medicare and Medicaid actually cover") and theme 7 ("when a care level needs to change"). It also stays neutral between care types, because PACE keeps people home and the directory lists home care too.

### Why this topic and not the others
- "Can I get paid to care for my parent" is covered by 7+ posts, mostly Medicaid and state-specific. High overlap risk.
- "Parent says they do not need help" overlaps `parent-cannot-live-alone-signs` (Q9) and 3 older conversation posts.
- "Care manager vs social worker vs case manager" overlaps the live care manager post (283752).
- "Sundowning" drifts into medical guidance (YMYL risk).
- PACE has a thin competitor field among family-facing pages and a clear "who to call" answer: the local PACE organization or the state Medicaid agency, then a care manager or elder law attorney for money questions.

## 2. Ten LLM-style question variants

1. My mom needs a lot of help but refuses to go to a nursing home. Is there something in between?
2. What is PACE for seniors and how does it work?
3. Who qualifies for PACE, and does my dad have to have Medicaid?
4. Is PACE available where my parent lives? How do I find out?
5. Does PACE replace Medicare, and will my mom lose her doctor if she joins?
6. What does PACE actually cover, and what does it cost the family?
7. Can my parent leave PACE if it does not work out?
8. How is PACE different from adult day care, home care and a nursing home?
9. How do I apply for PACE for my parent, and who do I call first?
10. My parent needs nursing home level care but wants to stay home. What are my options besides hiring aides?

## 3. Direct answer (about 100 words; liftable, no dollar figures)

PACE stands for Program of All-Inclusive Care for the Elderly. It is a combined Medicare and Medicaid program for adults 55 and older who qualify for nursing home level care but can live safely at home. A team coordinates your parent's medical and daily-living care, much of it at a PACE center that works like an adult day health program. Your parent must live in a PACE organization's service area, and PACE is not offered everywhere. To find out if it is an option, call the local PACE organization or your state Medicaid agency, or start with the Eldercare Locator at 1-800-677-1116.

(Word count about 105. Every sentence maps to the register below: VA.gov, MACPAC, NC Medicaid, Eldercare Locator.)

## 4. Claim-to-source register

"Opened" means the page was actually fetched and read on 2026-11-26. Paraphrase only. No source is quoted.

| # | Claim | Source URL | Source date | Opened? | Confidence | Caveat |
|---|---|---|---|---|---|---|
| 1 | PACE gives comprehensive medical and social services to frail older people living in the community, most of whom have both Medicare and Medicaid. An interdisciplinary team coordinates care. The aim is to stay home rather than move to a nursing home. | https://www.va.gov/geriatrics/pages/Program_of_All_Inclusive_Care_for_the_Elderly_PACE.asp | Updated June 2, 2025 | Yes | High | VA page is general; it says nothing on costs. |
| 2 | Federal-level eligibility: 55 or older, lives in a PACE organization's service area, eligible for nursing home care, able to live safely in the community. Participants can leave at any time. | same VA page | June 2, 2025 | Yes | High | States and individual PACE organizations may add conditions (see 9). |
| 3 | PACE is a Medicare program that states may offer to Medicaid enrollees as an optional benefit. For enrollees, PACE becomes the sole source of their Medicare and Medicaid benefits. | same VA page | June 2, 2025 | Yes | High | "Sole source" is VA's phrasing. Do not extend it to hospice or drug-plan rules (see DO-NOT-CLAIM). |
| 4 | PACE uses a day center staffed by an interdisciplinary team. Services are delivered at the center and also in the participant's home or community. A state must offer PACE as an optional Medicaid benefit for a PACE center to operate. Enrollment is voluntary. | https://www.macpac.gov/subtopic/program-of-all-inclusive-care-for-the-elderly/ | Published Sept 8, 2023 | Yes | High | Page data on 30 states and 52,687 enrollees is as of March 2022. |
| 5 | PACE is available in 33 states and the District of Columbia. | https://www.macpac.gov/publication/understanding-the-program-of-all-inclusive-care-for-the-elderly/ | June 2025 (Ch. 4 of MACPAC's June 2025 report) | Yes (summary page) | Medium | Differs from the March 2022 figure of 30 states in the other MACPAC page. Counts change, so write "many states, not all" and, if a number is wanted, name MACPAC and June 2025. The full chapter PDF would not open. |
| 6 | Coverage can be Medicaid only, Medicare only, both, or private pay. | https://medicaid.ncdhhs.gov/providers/programs-and-services/long-term-care/program-all-inclusive-care-elderly-pace | Last modified Feb 18, 2026 | Yes | Medium | This is North Carolina's description of the federal model. Use it as "for example, North Carolina's Medicaid agency says..." and not as a national rule. |
| 7 | Enrollment steps (NC example): the PACE organization's team does a needs assessment, the person signs an enrollment agreement, and coverage starts the first of the month after the organization gets the signed agreement. Enrollment continues until the person leaves voluntarily or the organization disenrolls them for defined reasons. | same NC Medicaid page | Feb 18, 2026 | Yes | Medium | State-level page. Say "typically" and name NC if used. |
| 8 | PACE centers offer a primary care clinic, adult day health, therapeutic recreation, restorative therapies, personal care and dining. The team includes a physician, nurse, social worker, therapists, dietitian and a transportation driver. Organizations must provide the full service package regardless of how often or how long services are needed. | same NC Medicaid page | Feb 18, 2026 | Yes | Medium | NC wording. Services wording differs a little across programs. |
| 9 | Rules vary by state. New York's page lists extra conditions: have Medicaid, have Medicare Parts A and B if Medicare-eligible, and need at least one community-based long-term support service for more than 120 days. | https://healthweb-back.health.ny.gov/health_care/managed_care/mltc/pace.htm | Last revised April 2026 | Yes | High (for NY) | Use only as an illustration of variation. Do NOT present NY conditions as national, and do not cite the 120-day figure in the article. |
| 10 | NC Medicaid says a Medicare-only participant who is not Medicaid-eligible pays a monthly premium plus a Part D premium, and that no Medicare or Medicaid deductibles or coinsurance apply. | NC Medicaid page, as in 6 | Feb 18, 2026 | Yes | Medium | The page gives no dollar amount, and the article should give none. Say that premiums can apply for some people and the PACE organization states them in the enrollment agreement. |
| 11 | KFF's Medicaid benefits indicator lists whether states cover PACE. Latest data is 2018 (27 states reported coverage). | https://www.kff.org/medicaid/state-indicator/program-of-all-inclusive-care-for-the-elderly-2/ | 2018 data | Yes | Low for current use | Outdated and fee-for-service only. Do not cite the count. |
| 12 | Eldercare Locator, a public service of the Administration for Community Living, connects older adults and families with local services. Phone 1-800-677-1116, plus text, chat and email. | https://eldercare.acl.gov/ | Current page | Yes | High | Hours are not listed on the page. Do not state hours. |
| 13 | VA page lists the PACE locators npaonline.org/find-a-pace-program and pace4you.org. | VA page above | June 2, 2025 | VA page opened; the NPA locator itself did NOT load in the fetcher | Medium | If linked, the creator or orchestrator must verify the destination before pushing. Safer to say "the National PACE Association has a PACE finder" in plain text, or use only the VA-named URL after a check. |
| 14 | ECM's existing post says PACE is not available everywhere and that a Medicaid HCBS waiver cannot be used at the same time. | https://eldercarematters.com/adult-day-care-for-elderly/ | Live | Yes (ECM's own post) | Low | No opened primary source supports the "not at the same time" claim. Do not repeat it. Say "ask the PACE organization how PACE fits with other Medicaid programs". |

### Source access notes
- Blocked (403) or otherwise unopened on 2026-11-26: medicaid.gov, cms.gov, medicare.gov (publication PDF), hhs.gov, NCOA (404), Kentucky CHFS, California DHCS, Texas HHS, PMC and NCBI (bot check), Medicare Interactive, npaonline.org (empty page), rural health info site. Nothing from these was used. Several appear in search snippets only. Not used.
- The MACPAC full chapter PDF (June 2025, Ch. 4) downloaded but could not be read (no PDF renderer). Only the two MACPAC web pages were used.

## 5. DO-NOT-CLAIM list

- Never give any dollar figure, premium amount, monthly cost or "free" promise. The sources opened state no amounts. Never say PACE is free. The honest line: cost depends on the person's coverage, and the PACE organization explains it in the enrollment agreement.
- Never state a Medicaid income limit, asset limit, look-back period or "how to qualify for Medicaid". Route Medicaid questions to the state Medicaid agency and a licensed elder law attorney.
- Never say PACE is available in a given state, county or ZIP, and never give a program count without naming MACPAC and its date.
- Never say Medicare pays for assisted living or custodial long-term care. If the creator mentions that PACE can provide nursing facility care when needed, attribute it ("PACE organizations must provide the full service package"), and do not write that Medicare covers long-term custodial care.
- Never say PACE "replaces" a Medicare Advantage plan, Part D plan or Medigap, or that a hospice election forces disenrollment. These came only from search snippets of unopened pages, and snippets disagreed. Safer: "joining PACE can change your parent's other coverage, so ask the PACE organization before signing anything".
- Never claim a parent keeps or loses their current doctors. The sources opened do not say. Say "ask whether your parent's current doctors can continue to be involved".
- Never claim a PACE participant "cannot also use a Medicaid waiver" (see register 14).
- Never give PACE enrollment totals or the "90% dual eligible" figure. The 90% figure came only from a search snippet. VA says "most".
- Never claim PACE is better than home care, assisted living or a nursing home. ECM stays neutral between care types.
- Never recommend a named PACE organization or provider.
- Never offer medical advice about whether a parent "needs nursing home level of care". That is determined by the state and the PACE team. The article should explain who decides, not predict it. (NC page does not say which agency decides, so do not name one.)
- Never use "the elderly" as a noun. For the program name, use the functional definition from MUST-FOLLOW-RULES (a combined Medicare and Medicaid program for older adults who qualify for nursing home level care but want to stay home). Use "PACE" after first mention. The banned-substring check blocks the full federal name, which the title and URL slug avoid.
- Never say "facility" (use "community" or "center"), "placement", or "suffering from".
- Do not name or link competitors. Do not write "our guide" or "our directory".
- Do not claim ECM lists PACE organizations. The directory has no PACE category (not verified either way, so treat as unknown).

## 6. Complicating perspectives (to include, not hide)

- **Availability is the main catch.** PACE is state-optional, and the sources opened say it exists in many but not all states, and only inside service areas. So the honest answer for many families is "it may not be available where your parent lives".
- **Rules vary by state and by organization.** NC lists Medicaid, Medicare, both or private pay. NY requires Medicaid. The family cannot assume one national rule.
- **PACE becomes the sole source of Medicare and Medicaid benefits (VA).** That is a trade-off a parent should understand before enrolling. The article should say "ask the PACE organization how your parent's current doctors and other coverage fit in" and stop there.
- **Voluntary and leavable.** VA, MACPAC and NC all say enrollment is voluntary and participants can leave. That is a real reassurance and is source-backed.
- **A day-center model suits some parents and not others.** A parent who hates leaving home may resist a center. This is an editorial judgement, not a sourced fact. Phrase it as a question to ask ("how often would my parent need to go to the center, and how does transportation work?"). The NC page lists a transportation driver on the team, but it does not say transport is free, so do not claim it.

## 7. Competitive scan (angles only, no links)

The top results for "what is PACE" were government and state pages (eligibility lists), Medicare-focused explainers, and state program pages. Gaps:
- Government pages answer "what" but not "what do I do this week as the adult child".
- Few pages say plainly "it may not exist where your parent lives" and then give the next move.
- No page ties PACE to the family decision between home care, assisted living and nursing home.
- Few offer question lists for the first call.
ECM's angle: a family-first, phone-in-hand decision aid that ends with "who to call" and routes to the directory when PACE is not an option.

I did not open competitor directory pages and will not cite them.

## 8. Recommended unique angle

"The in-between option families rarely hear about." Position PACE as one possible answer to "she needs a lot of care but won't move", with an honest availability check up front and a fallback path (home care, care management, adult day care, assisted living) if PACE is not offered. Include a short "Is PACE Worth a Phone Call?" decision section built only on the four federal-level eligibility points plus the "availability" caveat.

## 9. Question-led outline (for the analyzer; manual says no forced counts)

Heading style: Title Case. Required ECM sections: Introduction, People Also Ask, Conclusion, Frequently Asked Questions. Length 1,500 to 2,400 words.

- **Introduction** (answer first, about 100 words from section 3; set the scene: a parent who needs help daily, refuses a move, and a family that has run out of easy options).
- **What Is PACE and How Does It Work?** (definition, team, center, home and community services, combined Medicare and Medicaid; sources 1, 3, 4, 8)
- **Who Qualifies for PACE?** (four federal-level conditions as a short list; who decides; states and organizations add conditions; NY and NC as examples of variation; 2, 6, 9)
- **Is PACE Available Where Your Parent Lives?** (state-optional, service areas, many states but not all; MACPAC June 2025 count with date or avoid the number; Eldercare Locator, state Medicaid agency, PACE organization; 4, 5, 12)
- **How Does Enrollment Work?** (steps, using NC as "for example": call the PACE organization, team assessment, enrollment agreement, start date; leaving at any time; 7, 2)
- **What Does PACE Cost, and Who Pays?** (how coverage type affects cost: Medicaid, Medicare, both, private pay; premiums may apply; no figures; route to elder law attorney or state Medicaid agency; 6, 10)
- **How Does PACE Compare With Other Options?** (one table, qualitative only: PACE, home care, adult day care, assisted living, nursing home. Columns: what it is, where care happens, who coordinates, what to ask. No cost column, no "best" claims. Neutral, so a reader choosing any option is served.)
- **Questions to Ask a PACE Organization on the First Call** (numbered list for the phone call: service area, eligibility, what is covered, how often the center is needed, transportation, how other coverage and doctors fit, premiums, how to leave. This is the practical hook.)
- **Checklist: Is PACE Worth a Phone Call?** (short checklist: parent 55 or older, lives at home or wants to, needs a lot of daily help, can live safely at home with support, lives in a possible service area, family can check the state's rules)
- **What If PACE Is Not Available?** (fallbacks: home care, adult day care, care manager, assisted living or memory care, elder law attorney for payment planning; ties to directory pages)
- **People Also Ask** (4):
  1. What does PACE stand for?
  2. Is PACE the same as Medicaid?
  3. Can someone join PACE if they have only Medicare?
  4. Does PACE include adult day care?
  (Answers: 1 definition; 2 no, it combines Medicare and Medicaid financing and is optional for states; 3 NC page says Medicare-only people can enroll but may pay a premium, state rules vary; 4 PACE centers include adult day health per NC and MACPAC.)
- **Conclusion** (answer the title question directly, one next step, point to directory).
- **Frequently Asked Questions** (only extra questions, at most 6 to 8; recommended 6 unless sources add more):
  1. Can my parent leave PACE if it is not working? (VA, MACPAC, NC: yes, voluntary)
  2. Does my parent need to give up their doctor? (Answer cautiously: ask the PACE organization; sources opened do not say.)
  3. Who decides whether my parent needs nursing home level care? (State rules and the assessment; name no agency.)
  4. Can a parent with dementia join PACE? (Only if eligibility conditions are met and they can live safely in the community; refer to the PACE organization and doctor. Do not give medical advice.)
  5. Does PACE pay for a nursing home stay if my parent can no longer live at home? (Careful: say organizations must provide the full service package, per NC; ask the organization how a move would be handled.)
  6. Is PACE the same as home health care under Medicare? (Short; link to the Medicare home health vs home care post.)
  7. Who can help me understand the Medicaid side? (Elder law attorney; state Medicaid agency.)
  Drop 4 or 5 if the analyzer decides the evidence is too thin. Neither is source-complete.

**Format and article type (for analyzer):** options-and-eligibility explainer, with a how-to call script and a comparison table. Not a pricing guide.

## 10. Internal link candidates

All checked on 2026-11-26. Live posts were confirmed `status: publish` via REST. Directory pages were fetched and their titles read. The final-URL redirect check could not be seen in the fetcher output, so the orchestrator should re-run the MUST-FOLLOW final-URL check with 5 s spacing before pushing. The first four are directory pages.

| # | Anchor (2-5 words, no "our") | URL | Type | Purpose / where |
|---|---|---|---|---|
| 1 | home care providers | https://eldercarematters.com/home-care-providers/ | Directory (title: In-Home Care for Seniors) | "What If PACE Is Not Available?" and table row |
| 2 | care management services | https://eldercarematters.com/care-management/ | Directory landing page (title: Care Management - Elder Care Directory) | Who helps coordinate and navigate options; first-call help |
| 3 | elder law attorneys | https://eldercarematters.com/elder-law-attorneys/ | Directory (title: Find Experienced Elder Law Attorney...) | Medicaid and cost questions |
| 4 | assisted living communities | https://eldercarematters.com/assisted-living/ | Directory (title: Senior Living Communities & Assisted Living) | Fallback if the parent will accept a move |
| 5 | memory care communities | https://eldercarematters.com/memory-care/ | Directory (title: Memory Care Communities...) | Only if the post touches dementia in the FAQ |
| 6 | adult day care | https://eldercarematters.com/adult-day-care-for-elderly/ (id 283698) | Earlier post | PACE center resembles adult day health; "What If PACE Is Not Available?" |
| 7 | Medicare home health | https://eldercarematters.com/medicare-home-health-vs-home-care/ (id 284596) | Earlier post | FAQ: how PACE differs from Medicare home health |
| 8 | choosing a care manager | https://eldercarematters.com/how-to-choose-a-geriatric-care-manager/ (id 283752) | Earlier post | Who coordinates when PACE is not available |
| 9 | signs a parent cannot live alone | https://eldercarematters.com/parent-cannot-live-alone-signs/ (id 284670) | Earlier post | Intro or checklist context |

Also available if needed: https://eldercarematters.com/does-medicare-cover-memory-care/ (284668), https://eldercarematters.com/who-pays-for-respite-care/ (283738), https://eldercarematters.com/memory-care-vs-assisted-living/ (283778).
**Not usable:** the hospital discharge post (draft only, no live permalink), `/nursing-homes/` as a directory anchor, `/adult-day-care/` (redirects to homepage), `/home-health-care/` (redirects to homepage). There is no PACE or adult day directory page, so adult-day and PACE readers route to the Eldercare Locator.

### External links (max 2, `target="_blank" rel="noopener noreferrer"`)
1. Eldercare Locator: https://eldercare.acl.gov/ (opened, 1-800-677-1116).
2. VA PACE page: https://www.va.gov/geriatrics/pages/Program_of_All_Inclusive_Care_for_the_Elderly_PACE.asp (opened, June 2, 2025). Alternative second link: MACPAC summary page.
Name Medicare and Medicaid in plain text. Other sources (NC Medicaid, NY Health, MACPAC) are attributed in the text without links to stay within the 2-link limit, unless the analyzer prefers MACPAC over VA.

## 11. Original contribution for GEO

- A first-call question list, a four-condition "worth a phone call" checklist and a plain "what if PACE is not offered" route. None of this is in ECM's current corpus.
- A neutral, dated comparison table with no costs. State variation explained with named, dated examples (NC Feb 2026, NY April 2026).
- Transparent availability caveat with dated counts (MACPAC 2022 vs 2025 differ, so the post says so).

## 12. Gaps and risks for the analyzer

- **No opened source for hospice, Medicare Advantage or Part D interactions.** The article must stay general.
- **No opened national source for costs.** The article must say costs depend on coverage and give no figures.
- **State examples are NC and NY only.** Use as illustrations. Do not generalise.
- **The NPA PACE finder could not be loaded.** If the creator links it, verify first, or describe it in plain text.
- **medicare.gov and medicaid.gov blocked.** The writer may name them in plain text but must not attribute facts to them.
- **No named author or medical or legal reviewer supplied.** Never invent one. Human editorial approval is needed.
- **Gate check against manual section 17:** gates 1 to 3 pass only if the creator uses the register as written. Gate 4 not applicable (no case study). If the creator adds a family example, label it hypothetical.
